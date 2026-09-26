/*
 * labeler.c — search for vertex labelings of small connected graphs.
 *
 * Modes (first argument):
 *   sem   super edge-magic, in the Figueroa-Centeno--Ichishima--Muntaner-Batle
 *         form: a bijection f: V -> {1..n} whose m edge sums f(u)+f(v) are
 *         m consecutive integers.
 *   odd   odd-graceful: an injection f: V -> {0..2m-1} whose edge differences
 *         |f(u)-f(v)| are exactly {1,3,...,2m-1}.
 *   grac  graceful: an injection f: V -> {0..m} whose edge differences are
 *         exactly {1,...,m}.
 *
 * Input (stdin), one graph per line, either
 *   - a nauty gentreeg parent array "p1 p2 ... pn" (vertex i has parent p_i,
 *     the root has parent 0, vertices numbered 1..n), or
 *   - graph6 (vertices numbered 0..n-1).
 * Output (stdout), one line per graph:
 *   <input line> TAB <label of first vertex> <label of second vertex> ...
 * or, when the search gives up at the backtrack cap,
 *   FAIL TAB <input line>
 * or, when a complete search finishes without a labeling,
 *   NONE TAB <input line>
 * Search statistics go to stderr.
 *
 * Search: randomized depth-first labeling, one vertex at a time, always
 * choosing the eligible unlabelled vertex (adjacent to the labelled set) with
 * the fewest candidate labels, restarted with a growing backtrack budget.
 *
 * Pruning and symmetry reductions keep at least one labeling in every
 * symmetry class, so an exhausted search (NONE) means no labeling exists:
 *   - a labelled vertex needs at least as many distinct usable edge values as
 *     it has unlabelled neighbours (a necessary condition);
 *   - symmetry: the labeling problem is invariant under f -> c - f
 *     (c = n+1, m, 2m-1 for sem, grac, odd), so the first vertex gets a label
 *     in the lower half (sem, grac) or an even label (odd);
 *   - symmetry: in a tree rooted at the first vertex, sibling subtrees that are
 *     isomorphic as rooted trees can be exchanged together with their labels,
 *     so their roots get increasing labels; in other graphs only pendant
 *     vertices with a common neighbour are ordered this way.
 * Every labeling is re-checked by check_labels() before it is printed.
 * A NONE answer is only as trustworthy as this code; certificates are checked
 * by an independent program.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 60
#define K 127
typedef unsigned __int128 u128;

enum { SEM, ODD, GRAC, ALPHA };

static int mode;
static int n, m;
static int deg[MAXN], nbr[MAXN][MAXN];
static int lab[MAXN];
static int unl[MAXN];  /* number of unlabelled neighbours */
static int pred[MAXN]; /* symmetry predecessor: must be labelled first, with a smaller label */
static int nlab;
static u128 freeL, revFree; /* free labels; bit K-x set iff label x free */
static u128 freeV, revV;    /* unused edge values; bit K-d set iff value d unused */
static u128 labelMask;
static int minS, maxS;      /* sem: extreme edge sums so far */
static int lo, hi;
static long long bt, btlimit;
static uint64_t rng = 0x9E3779B97F4A7C15ULL;

static inline uint64_t xrand(void) {
    rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng;
}
static inline u128 bit(int i) { return (u128)1 << i; }
static inline u128 rangeMask(int a, int b) { /* bits a..b inclusive, 0<=a<=b<=127 */
    if (a > b) return 0;
    u128 hiM = (b >= 127) ? ~(u128)0 : (bit(b + 1) - 1);
    return hiM & ~(bit(a) - 1);
}
static inline int popc(u128 x) {
    return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64));
}
static inline int lowbit(u128 x) {
    uint64_t l = (uint64_t)x;
    return l ? __builtin_ctzll(l) : 64 + __builtin_ctzll((uint64_t)(x >> 64));
}

static int parse_line(char *s) {
    int i, j;
    n = m = 0;
    memset(deg, 0, sizeof deg);
    if (s[0] >= '0' && s[0] <= '9') { /* parent array */
        int par[MAXN + 1];
        char *p = s, *e;
        while (1) {
            long v = strtol(p, &e, 10);
            if (e == p) break;
            if (n >= MAXN) return 0;
            par[++n] = (int)v; p = e;
        }
        for (i = 1; i <= n; i++) {
            if (par[i] == 0) continue;
            int a = i - 1, b = par[i] - 1;
            if (b < 0 || b >= n || b == a) return 0;
            nbr[a][deg[a]++] = b; nbr[b][deg[b]++] = a; m++;
        }
        return 1;
    }
    n = s[0] - 63; /* graph6 */
    if (n < 1 || n > MAXN) return 0;
    const char *p = s + 1;
    int x = 0, bits = 0;
    for (j = 1; j < n; j++)
        for (i = 0; i < j; i++) {
            if (bits == 0) { if (!*p) return 0; x = *p++ - 63; bits = 6; }
            bits--;
            if ((x >> bits) & 1) { nbr[i][deg[i]++] = j; nbr[j][deg[j]++] = i; m++; }
        }
    return 1;
}

/* ---- symmetry predecessors ---- */
static int root;
static int color[MAXN];
static u128 classMask[2];
static void make_symmetry(void) {
    int i, j;
    root = 0;
    for (i = 1; i < n; i++) if (deg[i] > deg[root]) root = i;
    for (i = 0; i < n; i++) pred[i] = -1;
    { /* bipartition from the root (used by alpha mode) */
        int q[MAXN], h = 0, t = 0;
        for (i = 0; i < n; i++) color[i] = -1;
        color[root] = 0; q[t++] = root;
        while (h < t) {
            int v = q[h++];
            for (i = 0; i < deg[v]; i++) if (color[nbr[v][i]] < 0) { color[nbr[v][i]] = 1 - color[v]; q[t++] = nbr[v][i]; }
        }
    }
    if (m == n - 1) { /* tree: rooted-subtree isomorphism classes among siblings */
        int order[MAXN], par[MAXN], seen[MAXN] = {0}, h = 0, t = 0;
        order[t++] = root; seen[root] = 1; par[root] = -1;
        while (h < t) {
            int v = order[h++];
            for (i = 0; i < deg[v]; i++) {
                int w = nbr[v][i];
                if (!seen[w]) { seen[w] = 1; par[w] = v; order[t++] = w; }
            }
        }
        /* canonical ids: children before parents */
        static int code[MAXN][MAXN], clen[MAXN], id[MAXN];
        int ncodes = 0;
        for (int k = n - 1; k >= 0; k--) {
            int v = order[k], c[MAXN], nc = 0;
            for (i = 0; i < deg[v]; i++) if (nbr[v][i] != par[v]) c[nc++] = id[nbr[v][i]];
            for (i = 1; i < nc; i++) { /* insertion sort */
                int x = c[i]; j = i - 1;
                while (j >= 0 && c[j] > x) { c[j + 1] = c[j]; j--; }
                c[j + 1] = x;
            }
            int found = -1;
            for (int q = 0; q < ncodes && found < 0; q++)
                if (clen[q] == nc && !memcmp(code[q], c, nc * sizeof(int))) found = q;
            if (found < 0) { memcpy(code[ncodes], c, nc * sizeof(int)); clen[ncodes] = nc; found = ncodes++; }
            id[v] = found;
        }
        for (int v = 0; v < n; v++) {
            int last[MAXN];
            for (i = 0; i < ncodes; i++) last[i] = -1;
            for (i = 0; i < deg[v]; i++) {
                int w = nbr[v][i];
                if (w == par[v]) continue;
                if (last[id[w]] >= 0) pred[w] = last[id[w]];
                last[id[w]] = w;
            }
        }
    } else { /* pendant vertices sharing a neighbour */
        for (int v = 0; v < n; v++) {
            int last = -1;
            for (i = 0; i < deg[v]; i++) {
                int w = nbr[v][i];
                if (deg[w] != 1 || w == root) continue;
                if (last >= 0) pred[w] = last;
                last = w;
            }
        }
    }
}

/* labels x such that the edge {x, L} would carry an available value */
static inline u128 via(int L) {
    if (mode == SEM) {
        int wlo = 3, whi = 2 * n - 1;
        if (maxS >= 0) { wlo = maxS - (m - 1); whi = minS + (m - 1); }
        if (wlo < L + 1) wlo = L + 1;
        if (whi > L + n) whi = L + n;
        if (wlo > whi) return 0;
        return ((rangeMask(wlo, whi) & freeV) >> L) & labelMask;
    }
    return ((freeV << L) | (revV >> (K - L))) & labelMask;
}

/* number of distinct edge values a vertex labelled L can still offer */
static inline int distinct_values(int L) {
    if (mode == SEM) return popc(via(L) & freeL);
    u128 plus = (freeL >> L) & freeV;           /* d with L+d free */
    u128 minus = (revFree >> (K - L)) & freeV;  /* d with L-d free */
    return popc((plus | minus) & ~(u128)1);
}

static inline int edgeval(int x, int y) {
    if (mode == SEM) return x + y;
    return x > y ? x - y : y - x;
}

static void assign(int w, int x, int *vals, int nv) {
    lab[w] = x; nlab++;
    freeL &= ~bit(x); revFree &= ~bit(K - x);
    for (int t = 0; t < nv; t++) { freeV &= ~bit(vals[t]); revV &= ~bit(K - vals[t]); }
    for (int i = 0; i < deg[w]; i++) unl[nbr[w][i]]--;
}
static void unassign(int w, int x, int *vals, int nv) {
    lab[w] = -1; nlab--;
    freeL |= bit(x); revFree |= bit(K - x);
    for (int t = 0; t < nv; t++) { freeV |= bit(vals[t]); revV |= bit(K - vals[t]); }
    for (int i = 0; i < deg[w]; i++) unl[nbr[w][i]]++;
}

/* returns 1 found, 0 exhausted, -1 budget exceeded */
static int dfs(void) {
    if (nlab == n) return 1;
    int best = -1, bestc = 1 << 30;
    u128 bestmask = 0;
    for (int u = 0; u < n; u++) {
        if (lab[u] < 0 || unl[u] == 0) continue;
        if (distinct_values(lab[u]) < unl[u]) return 0;
        for (int i = 0; i < deg[u]; i++) {
            int w = nbr[u][i];
            if (lab[w] >= 0) continue;
            if (pred[w] >= 0 && lab[pred[w]] < 0) continue;
            u128 c = freeL;
            if (mode == ALPHA) c &= classMask[color[w]];
            for (int j = 0; j < deg[w]; j++) if (lab[nbr[w][j]] >= 0) c &= via(lab[nbr[w][j]]);
            if (pred[w] >= 0) c &= ~(bit(lab[pred[w]] + 1) - 1);
            int pc = popc(c);
            if (pc == 0) return 0;
            if (pc < bestc) { bestc = pc; best = w; bestmask = c; }
        }
    }
    if (best < 0) return 0; /* cannot happen for connected graphs */
    int w = best, cand[128], nc = 0;
    for (u128 c = bestmask; c; c &= c - 1) cand[nc++] = lowbit(c);
    int saveMin = minS, saveMax = maxS;
    for (int t = 0; t < nc; t++) {
        int r = t + (int)(xrand() % (uint64_t)(nc - t));
        int x = cand[r]; cand[r] = cand[t]; cand[t] = x;
        int vals[MAXN], nv = 0, ok = 1, nmin = minS, nmax = maxS;
        for (int j = 0; j < deg[w] && ok; j++) {
            int u = nbr[w][j];
            if (lab[u] < 0) continue;
            int v = edgeval(x, lab[u]);
            for (int s = 0; s < nv; s++) if (vals[s] == v) ok = 0;
            vals[nv++] = v;
            if (mode == SEM) {
                if (nmax < 0) { nmin = nmax = v; }
                else { if (v < nmin) nmin = v; if (v > nmax) nmax = v; }
                if (nmax - nmin > m - 1) ok = 0;
            }
        }
        if (!ok) { if (++bt > btlimit) return -1; continue; }
        assign(w, x, vals, nv);
        minS = nmin; maxS = nmax;
        int res = dfs();
        if (res != 0) return res;
        unassign(w, x, vals, nv);
        minS = saveMin; maxS = saveMax;
        if (++bt > btlimit) return -1;
    }
    return 0;
}


/* ---- caterpillars: explicit alpha-labeling (two-row zigzag drawing) ----
 * Spine s0..s(k-1) = non-leaf vertices. Top row: s0, leaves(s1), s2, leaves(s3), ...
 * bottom row: leaves(s0), s1, leaves(s2), s3, ... Top gets 0,1,2,... left to right,
 * bottom gets m, m-1, ... left to right; walking the edges in zigzag order the
 * differences are m, m-1, ..., 1. Returns 0 if the tree is not a caterpillar. */
static int alpha_caterpillar(int *f, int *top) {
    if (m != n - 1) return 0;
    if (n == 1) { f[0] = 0; top[0] = 1; return 1; }
    if (n == 2) { f[0] = 0; f[1] = 1; top[0] = 1; top[1] = 0; return 1; }
    int sdeg[MAXN], start = -1, k = 0, spine[MAXN];
    for (int v = 0; v < n; v++) {
        sdeg[v] = 0;
        if (deg[v] < 2) continue;
        for (int i = 0; i < deg[v]; i++) sdeg[v] += deg[nbr[v][i]] >= 2;
        if (sdeg[v] > 2) return 0;
        if (sdeg[v] <= 1 && start < 0) start = v;
    }
    if (start < 0) return 0;
    for (int v = start, prevv = -1; v >= 0; ) {
        spine[k++] = v;
        int nx = -1;
        for (int i = 0; i < deg[v]; i++) { int w = nbr[v][i]; if (deg[w] >= 2 && w != prevv) nx = w; }
        prevv = v; v = nx;
    }
    int nspine = 0;
    for (int v = 0; v < n; v++) nspine += deg[v] >= 2;
    if (k != nspine) return 0;
    int t = 0, b = m;
    for (int i = 0; i < k; i++) {
        /* top row element(s) contributed at this spine index, then bottom row */
        int v = spine[i];
        if (i % 2 == 0) { f[v] = t++; top[v] = 1; }
        else for (int j = 0; j < deg[v]; j++) { int w = nbr[v][j]; if (deg[w] == 1) { f[w] = t++; top[w] = 1; } }
    }
    for (int i = 0; i < k; i++) {
        int v = spine[i];
        if (i % 2 == 1) { f[v] = b--; top[v] = 0; }
        else for (int j = 0; j < deg[v]; j++) { int w = nbr[v][j]; if (deg[w] == 1) { f[w] = b--; top[w] = 0; } }
    }
    return 1;
}

/* check that lab[] is a labeling of the current mode (used after constructions) */
static int check_labels(void) {
    int seenL[256] = {0}, seenV[256] = {0}, mn = 1 << 30, mx = -1;
    for (int v = 0; v < n; v++) {
        if (lab[v] < lo || lab[v] > hi || seenL[lab[v]]++) return 0;
    }
    for (int v = 0; v < n; v++)
        for (int i = 0; i < deg[v]; i++) {
            int w = nbr[v][i];
            if (w < v) continue;
            int val = edgeval(lab[v], lab[w]);
            if (seenV[val]++) return 0;
            if (mode == ODD && !(val & 1)) return 0;
            if ((mode == GRAC || mode == ALPHA) && (val < 1 || val > m)) return 0;
            if (val < mn) mn = val;
            if (val > mx) mx = val;
        }
    if (mode == SEM && mx - mn != m - 1) return 0;
    if (mode == ALPHA) { /* threshold property: the root's class gets exactly the labels 0..a-1 */
        int a = 0;
        for (int v = 0; v < n; v++) a += color[v] == color[root];
        for (int v = 0; v < n; v++)
            if ((color[v] == color[root]) != (lab[v] < a)) return 0;
    }
    return 1;
}

/* try the caterpillar construction; returns 1 and fills lab[] on success */
static int construct(void) {
    int f[MAXN], top[MAXN];
    if (mode == ALPHA) return 0; /* alpha search handles the class orientation itself */
    if (!alpha_caterpillar(f, top)) return 0;
    int lam = -1;
    for (int v = 0; v < n; v++) if (top[v] && f[v] > lam) lam = f[v];
    for (int v = 0; v < n; v++) {
        if (mode == GRAC) lab[v] = f[v];
        else if (mode == SEM) lab[v] = top[v] ? lam - f[v] + 1 : f[v] + 1;
        else lab[v] = top[v] ? 2 * f[v] : 2 * f[v] - 1;
    }
    return check_labels();
}

/* one complete randomized attempt from the root with the given sum window
 * (sem only; w0 < 0 means a free window). returns 1 found, 0 exhausted, -1 budget */
static int attempt(int *cand, int nc, int w0) {
    freeL = labelMask; revFree = 0;
    for (int x = lo; x <= hi; x++) revFree |= bit(K - x);
    for (int i = 0; i < n; i++) { lab[i] = -1; unl[i] = deg[i]; }
    nlab = 0; bt = 0;
    if (w0 >= 0) { minS = w0; maxS = w0 + m - 1; } else { minS = 1 << 30; maxS = -1; }
    int res = 0;
    for (int t = 0; t < nc && res == 0; t++) {
        int r = t + (int)(xrand() % (uint64_t)(nc - t));
        int x = cand[r]; cand[r] = cand[t]; cand[t] = x;
        assign(root, x, 0, 0);
        res = dfs();
        if (res == 0) { unassign(root, x, 0, 0); if (++bt > btlimit) res = -1; }
    }
    return res;
}

static u128 values;
static int fixwin = 1; /* sem: branch on the position of the sum window */
static int useConstruct = 1;
static long long nconstructed = 0;
static int skipCycle = 0;
static long long ncycles = 0;

/* returns backtracks used (>=0), -1 if the cap was hit, -2 if no labeling exists */
static long long solve(long long cap) {
    long long total = 0;
    btlimit = 256;
    switch (mode) {
    case SEM: lo = 1; hi = n; break;
    case ODD: lo = 0; hi = 2 * m - 1; break;
    case GRAC: case ALPHA: lo = 0; hi = m; break;
    }
    if (mode == ALPHA) {
        int a = 0;
        for (int i = 0; i < n; i++) a += color[i] == 0;
        classMask[0] = rangeMask(0, a - 1);
        classMask[1] = rangeMask(a, m);
    }
    if (m == 0) {
        if (mode == ODD) return -2; /* no injection into the empty range {0..2m-1} */
        lab[0] = (mode == SEM) ? 1 : 0;
        return 0;
    }
    labelMask = rangeMask(lo, hi);
    if (useConstruct && construct()) { nconstructed++; return 0; }
    if (mode == SEM) values = rangeMask(3, 2 * n - 1);
    else if (mode == GRAC || mode == ALPHA) values = rangeMask(1, m);
    else { values = 0; for (int d = 1; d <= 2 * m - 1; d += 2) values |= bit(d); }
    /* labels allowed for the first vertex, by the complement symmetry */
    u128 rootMask;
    if (mode == ODD) { rootMask = 0; for (int x = 0; x <= hi; x += 2) rootMask |= bit(x); }
    else if (mode == ALPHA) rootMask = classMask[0]; /* complement maps alpha to alpha with classes swapped */
    else rootMask = rangeMask(lo, (lo + hi) / 2);
    int cand[128], nc = 0;
    for (u128 c = rootMask; c; c &= c - 1) cand[nc++] = lowbit(c);
    u128 revValues = 0;
    for (int d = 0; d <= 127; d++) if (values & bit(d)) revValues |= bit(K - d);

    if (mode == SEM && fixwin) {
        /* window start w0 ranges over 3..n+1; central windows are tried first
         * (they are the ones that occur in practice) and every window is
         * eventually searched to exhaustion, so the search stays complete. */
        int win[128], nw = 0;
        for (int w0 = 3; w0 <= n + 1; w0++) win[nw++] = w0;
        int twoc = n + 4; /* windows w0 and n+4-w0 are mirror images */
        for (int i = 1; i < nw; i++) { /* sort by distance from the centre */
            int x = win[i], j = i - 1, dx = abs(2 * x - twoc);
            while (j >= 0 && abs(2 * win[j] - twoc) > dx) { win[j + 1] = win[j]; j--; }
            win[j + 1] = x;
        }
        for (int round = 0; nw > 0; round++) {
            int lim = 2 + round;
            for (int i = 0; i < nw && i < lim; ) {
                freeV = values & rangeMask(win[i], win[i] + m - 1); revV = 0;
                for (int d = 0; d <= 127; d++) if (freeV & bit(d)) revV |= bit(K - d);
                int res = attempt(cand, nc, win[i]);
                total += bt;
                if (res == 1) return total;
                if (res == 0) { for (int j = i; j + 1 < nw; j++) win[j] = win[j + 1]; nw--; continue; }
                i++;
                if (total > cap) return -1;
            }
            btlimit += btlimit / 2;
        }
        return -2;
    }
    while (1) {
        freeV = values; revV = revValues;
        int res = attempt(cand, nc, -1);
        total += bt;
        if (res == 1) return total;
        if (res == 0) return -2;
        if (total > cap) return -1;
        btlimit += btlimit / 2;
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s sem|odd|grac|alpha [cap] [seed]\n", argv[0]); return 2; }
    if (!strcmp(argv[1], "sem")) mode = SEM;
    else if (!strcmp(argv[1], "odd")) mode = ODD;
    else if (!strcmp(argv[1], "grac")) mode = GRAC;
    else if (!strcmp(argv[1], "alpha")) mode = ALPHA;
    else { fprintf(stderr, "unknown mode %s\n", argv[1]); return 2; }
    long long cap = argc > 2 ? atoll(argv[2]) : 100000000LL;
    if (getenv("FREEWIN")) fixwin = 0;
    if (getenv("NOCONSTRUCT")) useConstruct = 0;
    if (getenv("SKIPCYCLE")) skipCycle = 1;
    if (argc > 3) rng ^= strtoull(argv[3], 0, 10) * 0x2545F4914F6CDD1DULL;
    if (!rng) rng = 1;

    static char line[4096];
    long long count = 0, fails = 0, none = 0, sumbt = 0, maxbt = 0, hist[64] = {0};
    static char hardest[4096];
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    while (fgets(line, sizeof line, stdin)) {
        size_t L = strlen(line);
        while (L && (line[L - 1] == '\n' || line[L - 1] == '\r')) line[--L] = 0;
        if (!L || line[0] == '>') continue;
        if (!parse_line(line)) { fprintf(stderr, "bad line: %s\n", line); return 1; }
        if (2 * m + 2 > 127 || n + 1 > 127) { fprintf(stderr, "graph too large: %s\n", line); return 1; }
        if (skipCycle && m == n) {
            int allTwo = 1;
            for (int i = 0; i < n; i++) allTwo &= deg[i] == 2;
            if (allTwo) { printf("CYCLE\t%s\n", line); ncycles++; continue; }
        }
        make_symmetry();
        count++;
        long long r = solve(cap);
        if (r < 0) {
            if (r == -2) none++; else fails++;
            printf("%s\t%s\n", r == -2 ? "NONE" : "FAIL", line);
            continue;
        }
        if (m > 0 && !check_labels()) {
            fprintf(stderr, "internal error: invalid labeling produced for %s\n", line);
            return 4;
        }
        sumbt += r;
        if (r > maxbt) { maxbt = r; strcpy(hardest, line); }
        int b = 0; while (b < 63 && (1LL << b) <= r) b++;
        hist[b]++;
        fputs(line, stdout); putchar('\t');
        for (int i = 0; i < n; i++) printf(i ? " %d" : "%d", lab[i]);
        putchar('\n');
    }
    if (ferror(stdin)) { fprintf(stderr, "read error on stdin\n"); return 3; }
    if (fflush(stdout) != 0 || ferror(stdout)) { fprintf(stderr, "write error on stdout\n"); return 3; }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double secs = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    fprintf(stderr, "mode=%s graphs=%lld labelled=%lld fail=%lld none=%lld time=%.2fs "
            "mean_bt=%.1f max_bt=%lld constructed=%lld cycles_skipped=%lld hardest=[%s]\n", argv[1], count,
            count - fails - none, fails, none, secs,
            count ? (double)sumbt / count : 0.0, maxbt, nconstructed, ncycles, hardest);
    fprintf(stderr, "bt_hist(log2):");
    for (int b = 0; b < 64; b++) if (hist[b]) fprintf(stderr, " %d:%lld", b, hist[b]);
    fprintf(stderr, "\n");
    return 0;
}
