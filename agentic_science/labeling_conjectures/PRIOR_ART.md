# Prior art

Every entry was retrieved during this work unless marked **UNVERIFIED**. The audit ran on 26 Sep 2026. It used the main survey plus targeted searches (at most 15 web calls), and did not search MathSciNet, zbMATH or Chinese-language venues.

## The conjectures and their verification bounds

| Result | Authors, year | Where | Status | Our reading |
|---|---|---|---|---|
| Every nontrivial tree is super edge-magic (C1) | Enomoto, Lladó, Nakamigawa, Ringel, 1998 | *SUT J. Math.* 34 (1998) 105–109 | Conjecture, open | Stated as open in Gallian 28th ed. (2025) §5.2 and in arXiv:2211.04029 (2022). |
| All trees with ≤ 17 vertices are super edge-magic | S.M. Lee, Q.X. Shan, 2002 | Talk, 16th MCCCC, Carbondale, Nov 2002 | Not peer reviewed; no refereed version found | The standing bound: Gallian 2025 §5.2; Ichishima–López–Muntaner-Batle–Takahashi, arXiv:2211.04029, p. 2. |
| Every tree is odd-graceful (C2) | Gnanajothi, 1991 | PhD thesis, Madurai Kamaraj Univ. (**UNVERIFIED**, cited via Gallian) | Conjecture, open | Gallian 2025 §3.6. |
| All trees of order ≤ 10 are odd-graceful | Gnanajothi, 1991 | thesis | — | Gallian 2025 §3.6. |
| All trees of order ≤ 12 are odd-graceful | Barrientos | arXiv:0807.3738 (retrieved via ar5iv); *AKCE* 6 (2009) 307–313 (**UNVERIFIED**) | One sentence; labelings "posted on a website" | The standing bound. Not stated whether the check was by computer. |
| Graceful tree conjecture verified to 35 vertices | Fang, 2010 | arXiv:1003.3045 | Distributed computation | Different property. Graceful does not imply super edge-magic or odd-graceful. |
| Harmonious trees verified to 31 vertices | Fang, 2011 | arXiv:1106.3490 | — | Different property. A super edge-magic tree is harmonious, not conversely. |

## Implications between labelings (KNOWN)

- **α ⇒ odd-graceful.** Every graph with an α-labeling is odd-graceful: Gnanajothi (Gallian §3.6); Barrientos, arXiv:0807.3738, Thm 1.
- **α ⇒ super edge-magic, for trees.** Gallian §5.2. arXiv:2211.04029, Thm 3.3 (Ichishima–Oshima 2011) gives μ_s(G) ≤ |E| − |V| + 1 for α-graphs, which is 0 for trees.
- **Consecutive-sums characterization.** A graph is super edge-magic iff there is a bijection f : V → {1..|V|} whose edge sums are |E| consecutive integers: Figueroa-Centeno, Ichishima, Muntaner-Batle, *Discrete Math.* 231 (2001) 153–168, Lemma 1 (restated as Lemma 1.1 in arXiv:2211.04029).
- **Caterpillars.** Caterpillars are super edge-magic (Enomoto et al. 1998) and have α-labelings (classical).
- **Long diameter.** Trees of order n with diameter ≥ n − 5 are super edge-magic: Fukuchi–Oshima (via arXiv:2211.04029).
- **Short diameter.** Trees of diameter ≤ 5 are odd-graceful: Barrientos, arXiv:0807.3738.

## α-deficit computations and what they imply (KNOWN computation; the implication is apparently unstated)

Brinkmann, Crevals, Mélot, Rylands, Steffen, "α-Labelings and the Structure of Trees with Nonzero α-Deficit", *DMTCS* 14:1 (2012) 159–174, https://dmtcs.episciences.org/569.
- They computed the α-deficit of every tree with ≤ 26 vertices, of max-degree-3 trees with ≤ 36 vertices, max-degree-4 with ≤ 32, and max-degree-5 with ≤ 31.
- Appendix A gives counts of trees with nonzero deficit.
- Summed totals: 1, 2, 5, 11, 22, 44, 82, 147, 254, 432, 744, 1251, 2080, 3374, 5582, 8971, 14461, 22940, 36903, 58241 for n = 7..26.
- We reproduced n ≤ 15 exactly (`REPRODUCTION.md` R1).

Combined with the two implications above, their data imply both conjectures for every tree with ≤ 26 vertices **except the deficitary trees**:
- about 1.5 × 10⁵ trees remain open for C1 (n = 18..26), and a similar number for C2 (n = 13..26);
- for max degree 3, at most 8 trees with ≤ 36 vertices remain open for C1 (2 at n = 23, 6 at n = 31), and 9 for C2.

The audit found no source that states this implication; Brinkmann et al. do not mention either labeling. It also rests on their computation, which published no α-labelings: the code is "available from the authors", and their two programs were cross-checked only to 19 vertices. **So it is not a certificate.** Our verification does not use it. It is stated here so that our contribution is described accurately: the new content is (i) certificates for every tree and (ii) the resolution of the deficitary trees.

## Related 2026 work (checked, not overlapping)

- **Lingsen Meng, arXiv:2608.23881 (Aug 2026).** Edge-graceful trees of odd order with at most two degree-2 vertices (Lee's 1989 conjecture). This is a different labeling. The exhaustive part covers 2,245,070 restricted trees.
- **Lingsen Meng, Zenodo 10.5281/zenodo.22652143 (Sep 2026)** and https://github.com/lsmeng/super-edge-magic-spiders. Super edge-magic labelings of spiders with equal legs. Its "negative searches" exclude construction patterns, not spiders. It gives no bound for all trees and no counterexample.

## Seen only in search results (UNVERIFIED)

- Ichishima et al., "The consecutively super edge-magic deficiency of graphs and related concepts", *EJGTA* (https://www.ejgta.org/index.php/ejgta/article/view/785).
- Brankovic, survey of computer searches for graceful labelings, *EJGTA* (https://www.ejgta.org/index.php/ejgta/article/view/1057).
- arXiv:2308.10661, super edge-magicness and degree sequences.
- Yao et al., topological-coding papers on odd-graceful variants (arXiv:1512.08634 and later).
- Zhou–Yao–Chen–Tao, lobsters odd-graceful.

## Truszczyński's conjecture (unicyclic graphs)

- **Conjecture.** Truszczyński, "Graceful unicyclic graphs", *Demonstratio Math.* 17 (1984): every unicyclic graph except C_n with n ≡ 1, 2 (mod 4) is graceful.
- **Status.** Gallian 2025 §2.2 (p. 18): "a proof of Truszczyński's conjecture seems out of reach in the near future". The survey reports no computational verification bound. The 2020 survey by M. Pambe Biatch, J. Bagga and S. Arumugam (*AKCE* 17(2), "A survey and a new class of graceful unicyclic graphs") could not be retrieved (HTTP 403) and is **UNVERIFIED** on this point.
- **Cycles.** C_n is graceful iff n ≡ 0, 3 (mod 4) (Rosa).
- **Web re-check 2026-09-27.** Searches for computer or exhaustive verification of Truszczyński's conjecture found only
  structural results (graceful classes; forests embedded in graceful unicyclic graphs, AKCE 17 (2020),
  doi:10.1016/j.akcej.2019.02.007). OEIS has no "graceful unicyclic" sequence. The 2020 survey
  (doi:10.1080/09728600.2020.1832853) again returned HTTP 403.
- **Prior exhaustive bound found (2026-09-27, merge run): n ≤ 9.** This corrects the "no bound" statements above.
  - Arumugam and Bagga, *Graceful labeling algorithms and complexity – a survey*, J. Indones. Math. Soc., Special
    Edition (2011) 1–9, §3 (read from the PDF), state: "Doma [12] studied unicyclic graphs in which the cycle length is
    3 through 9, and showed that all unicyclic graphs on up to nine edges (except C5, C6 and C9) are graceful." Their
    reference [12] is J. Doma, *Unicyclic graceful graphs*, M.S. thesis, McMaster University, 1991. The thesis itself
    was not seen.
  - Nagoji Rao, arXiv:2006.03801 (a 1999 talk), Conjecture 3.14, reports the conjecture "verified for unicyclic graphs
    of order 8 and all unicyclic graphs of order 9 with a 5-cycle".
  - **Third retrieval attempt (2026-09-27, evening scheduled run).** The 2020 AKCE survey returned HTTP 403 again at
    tandfonline (full and PDF), ResearchGate, and Scribd (the Scribd copy did not render). Search-engine abstracts of
    the survey page reproduce only the Doma sentence ("all unicyclic graphs on up to nine edges (except C5, C6 and
    C9) are graceful") and Gallian's "out of reach" remark; no larger computer bound surfaced. The survey's full text
    remains **UNVERIFIED**; a library copy is still needed.
  - **Fourth retrieval attempt (2026-10-02, scheduled run).**
    * Semantic Scholar lists the survey as Gold open access (CC BY), with its PDF at tandfonline. That PDF, the full
      text page, CORE and the Wayback Machine (no snapshot) were all refused or empty (HTTP 403, Cloudflare). fatcat
      reset the connection.
    * A web search found J. Bagga's abstract for the 2021 FAU combinatorics conference, "Graceful Labelings of
      Unicyclic Graphs" (math.fau.edu/combinatorics2021/bagga022521.pdf). It summarises the same survey and says
      only that Truszczyński's conjecture "is still open". It gives no computational bound.
    * The full text is still **UNVERIFIED**. Since it is CC BY, a human with ordinary browser access should be able
      to download it.
  - **zbMATH / OpenAlex check (2026-09-27, later scheduled run).** The survey is Zbl 1477.05159 (DOI match via the
    zbMATH Open API). The zbMATH review by R. Euler says: "This conjecture is still open and the authors survey large
    classes of unicyclic graphs known to be graceful. Finally, they show the gracefulness of [star-plus-paths
    unicyclic graphs whose cycle-edge deletion gives a lobster]." The full abstract (OpenAlex, CC BY) mentions only
    the survey and a new class. Neither the review nor the abstract mentions a computer verification. A zbMATH
    search for "graceful unicyclic" (71 records) found no exhaustive-verification paper either; the closest are
    Bagga–Heinz 2010 (Zbl 1231.05226; all graceful labelings of Sun(n,k)) and Pambe Biatch–Bagga–Fotso 2019
    (Zbl 1428.05264; specific classes). The survey's full text is still unread, so it stays **UNVERIFIED**, but the
    risk that it contains a larger bound is now lower.
    2026-10-02 re-check. The full text is still blocked: tandfonline returns HTTP 403 (Cloudflare) for the PDF and
    HTML, and the Semantic Scholar and OpenAlex open-access links point back to tandfonline. The survey's reference
    list, from the Semantic Scholar API (10 of its 11 references resolved), contains no computer-verification
    source and does not list Doma's thesis:
    * Truszczyński 1984;
    * Gallian's dynamic survey;
    * Gallian 1989;
    * "New Classes of Graceful Unicyclic Graphs" (2015);
    * "Gracefully Cultivating Trees on a Cycle" (2015);
    * "New Results on Graceful Unicyclic Graphs" (2018);
    * wheels (1979), pendant edges (2005), super edge-magic (2006), and one unrelated item.
    This is indirect evidence only. Status stays **UNVERIFIED**. Bagga's FAU 2021 talk abstract on the same survey
    (https://www.math.fau.edu/combinatorics2021/bagga022521.pdf) calls the conjecture "still open" and mentions no
    computation.
  - Bagga, Heinz and Majumder (2007, 2008, 2010) generate all graceful labelings of particular unicyclic classes; this
    is not an exhaustive verification of all graphs of an order.
  - Consequence: our n ≤ 19 extends the known exhaustive bound from 9 to 19 (n ≤ 18 at the time of the correction). It is not a first bound.
  - Earlier audits did not find this, because the Gallian 2025 §2.2 passage they relied on gives no bound.
