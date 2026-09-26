//! Streaming SHA-256 (FIPS 180-4).
//!
//! Two compression back ends compute the same function:
//!   * `compress_soft`: portable reference implementation;
//!   * `compress_ni`:   x86-64 SHA extensions (selected at run time when the
//!                      CPU has them).
//! `selftest` checks both against the NIST test vectors and against each other
//! on random inputs; the run scripts also compare with `sha256sum`.

const H0: [u32; 8] = [
    0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19,
];

const K: [u32; 64] = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
];

/// True when the CPU supports the SHA extensions (plus the SSE levels the
/// accelerated routine uses).
pub fn ni_available() -> bool {
    #[cfg(target_arch = "x86_64")]
    {
        std::is_x86_feature_detected!("sha")
            && std::is_x86_feature_detected!("sse2")
            && std::is_x86_feature_detected!("ssse3")
            && std::is_x86_feature_detected!("sse4.1")
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        false
    }
}

#[derive(Clone)]
pub struct Sha256 {
    state: [u32; 8],
    buf: [u8; 64],
    buflen: usize,
    total: u64,
    ni: bool,
}

impl Sha256 {
    /// Hasher using the fastest available back end.
    pub fn new() -> Self {
        Self::with_ni(true)
    }

    /// `want_ni = false` forces the portable back end.
    pub fn with_ni(want_ni: bool) -> Self {
        Sha256 { state: H0, buf: [0u8; 64], buflen: 0, total: 0, ni: want_ni && ni_available() }
    }

    pub fn backend(&self) -> &'static str {
        if self.ni {
            "x86-sha-ni"
        } else {
            "portable"
        }
    }

    fn compress(&mut self, blocks: &[u8]) {
        debug_assert!(blocks.len() % 64 == 0);
        #[cfg(target_arch = "x86_64")]
        {
            if self.ni {
                // SAFETY: `ni` is only true when `ni_available()` confirmed the
                // required CPU features.
                unsafe { compress_ni(&mut self.state, blocks) };
                return;
            }
        }
        compress_soft(&mut self.state, blocks);
    }

    pub fn update(&mut self, mut data: &[u8]) {
        self.total = self.total.wrapping_add(data.len() as u64);
        if self.buflen > 0 {
            let take = (64 - self.buflen).min(data.len());
            self.buf[self.buflen..self.buflen + take].copy_from_slice(&data[..take]);
            self.buflen += take;
            data = &data[take..];
            if self.buflen < 64 {
                return;
            }
            let block = self.buf;
            self.compress(&block);
            self.buflen = 0;
        }
        let full = data.len() & !63usize;
        if full > 0 {
            self.compress(&data[..full]);
        }
        let rest = &data[full..];
        self.buf[..rest.len()].copy_from_slice(rest);
        self.buflen = rest.len();
    }

    pub fn finish(mut self) -> [u8; 32] {
        let bit_len = self.total.wrapping_mul(8);
        let mut pad = [0u8; 64];
        pad[0] = 0x80;
        let padlen = if self.buflen < 56 { 56 - self.buflen } else { 120 - self.buflen };
        self.update(&pad[..padlen]);
        self.update(&bit_len.to_be_bytes());
        assert_eq!(self.buflen, 0);
        let mut out = [0u8; 32];
        for i in 0..8 {
            out[4 * i..4 * i + 4].copy_from_slice(&self.state[i].to_be_bytes());
        }
        out
    }

    pub fn finish_hex(self) -> String {
        to_hex(&self.finish())
    }
}

pub fn to_hex(bytes: &[u8]) -> String {
    const HEX: &[u8; 16] = b"0123456789abcdef";
    let mut s = String::with_capacity(bytes.len() * 2);
    for &b in bytes {
        s.push(HEX[(b >> 4) as usize] as char);
        s.push(HEX[(b & 15) as usize] as char);
    }
    s
}

fn compress_soft(state: &mut [u32; 8], blocks: &[u8]) {
    let mut w = [0u32; 64];
    for block in blocks.chunks_exact(64) {
        for t in 0..16 {
            w[t] = u32::from_be_bytes([block[4 * t], block[4 * t + 1], block[4 * t + 2], block[4 * t + 3]]);
        }
        for t in 16..64 {
            let s0 = w[t - 15].rotate_right(7) ^ w[t - 15].rotate_right(18) ^ (w[t - 15] >> 3);
            let s1 = w[t - 2].rotate_right(17) ^ w[t - 2].rotate_right(19) ^ (w[t - 2] >> 10);
            w[t] = w[t - 16].wrapping_add(s0).wrapping_add(w[t - 7]).wrapping_add(s1);
        }
        let [mut a, mut b, mut c, mut d, mut e, mut f, mut g, mut h] = *state;
        for t in 0..64 {
            let big_s1 = e.rotate_right(6) ^ e.rotate_right(11) ^ e.rotate_right(25);
            let ch = (e & f) ^ (!e & g);
            let t1 = h.wrapping_add(big_s1).wrapping_add(ch).wrapping_add(K[t]).wrapping_add(w[t]);
            let big_s0 = a.rotate_right(2) ^ a.rotate_right(13) ^ a.rotate_right(22);
            let maj = (a & b) ^ (a & c) ^ (b & c);
            let t2 = big_s0.wrapping_add(maj);
            h = g;
            g = f;
            f = e;
            e = d.wrapping_add(t1);
            d = c;
            c = b;
            b = a;
            a = t1.wrapping_add(t2);
        }
        state[0] = state[0].wrapping_add(a);
        state[1] = state[1].wrapping_add(b);
        state[2] = state[2].wrapping_add(c);
        state[3] = state[3].wrapping_add(d);
        state[4] = state[4].wrapping_add(e);
        state[5] = state[5].wrapping_add(f);
        state[6] = state[6].wrapping_add(g);
        state[7] = state[7].wrapping_add(h);
    }
}

#[cfg(target_arch = "x86_64")]
#[target_feature(enable = "sha,sse2,ssse3,sse4.1")]
unsafe fn compress_ni(state: &mut [u32; 8], blocks: &[u8]) {
    use core::arch::x86_64::*;

    // Byte-swap each 32-bit lane (message words are big-endian).
    let bswap = _mm_set_epi64x(0x0c0d_0e0f_0809_0a0b_u64 as i64, 0x0405_0607_0001_0203_u64 as i64);

    // Repack (A..H) into the ABEF / CDGH register layout used by SHA256RNDS2.
    let dcba = _mm_loadu_si128(state.as_ptr() as *const __m128i);
    let hgfe = _mm_loadu_si128(state.as_ptr().add(4) as *const __m128i);
    let cdab = _mm_shuffle_epi32::<0xB1>(dcba);
    let efgh = _mm_shuffle_epi32::<0x1B>(hgfe);
    let mut abef = _mm_alignr_epi8::<8>(cdab, efgh);
    let mut cdgh = _mm_blend_epi16::<0xF0>(efgh, cdab);

    for block in blocks.chunks_exact(64) {
        let abef_save = abef;
        let cdgh_save = cdgh;
        let p = block.as_ptr() as *const __m128i;
        let mut m = [
            _mm_shuffle_epi8(_mm_loadu_si128(p), bswap),
            _mm_shuffle_epi8(_mm_loadu_si128(p.add(1)), bswap),
            _mm_shuffle_epi8(_mm_loadu_si128(p.add(2)), bswap),
            _mm_shuffle_epi8(_mm_loadu_si128(p.add(3)), bswap),
        ];
        for i in 0..16 {
            if i >= 4 {
                // W[4i..4i+4] from W[4i-16..4i): m[i%4] currently holds W[4i-16..],
                // m[(i+1)%4] W[4i-12..], m[(i+2)%4] W[4i-8..], m[(i+3)%4] W[4i-4..].
                let t = _mm_sha256msg1_epu32(m[i % 4], m[(i + 1) % 4]);
                let t = _mm_add_epi32(t, _mm_alignr_epi8::<4>(m[(i + 3) % 4], m[(i + 2) % 4]));
                m[i % 4] = _mm_sha256msg2_epu32(t, m[(i + 3) % 4]);
            }
            let wk = _mm_add_epi32(m[i % 4], _mm_loadu_si128(K.as_ptr().add(4 * i) as *const __m128i));
            cdgh = _mm_sha256rnds2_epu32(cdgh, abef, wk);
            abef = _mm_sha256rnds2_epu32(abef, cdgh, _mm_shuffle_epi32::<0x0E>(wk));
            // After the two double-rounds the roles swap back: `abef` holds the
            // new ABEF, `cdgh` the new CDGH.
        }
        abef = _mm_add_epi32(abef, abef_save);
        cdgh = _mm_add_epi32(cdgh, cdgh_save);
    }

    let feba = _mm_shuffle_epi32::<0x1B>(abef);
    let dchg = _mm_shuffle_epi32::<0xB1>(cdgh);
    let dcba = _mm_blend_epi16::<0xF0>(feba, dchg);
    let hgfe = _mm_alignr_epi8::<8>(dchg, feba);
    _mm_storeu_si128(state.as_mut_ptr() as *mut __m128i, dcba);
    _mm_storeu_si128(state.as_mut_ptr().add(4) as *mut __m128i, hgfe);
}
