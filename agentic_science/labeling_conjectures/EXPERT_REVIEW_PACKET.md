# Expert review packet — labeling verification (C1 to 23, C2 to 24, Truszczyński to 19)

Date: 2026-09-27. Status: `EXPERT_REVIEW_READY` (computational claims). Not peer reviewed; not submitted.

## 1. Claim
Every tree with 2 ≤ n ≤ 23 vertices is super edge-magic (Enomoto–Lladó–Nakamigawa–Ringel 1998; published bound 17).
Every tree with n ≤ 24 vertices is odd-graceful (Gnanajothi 1991; published bound 12). Every unicyclic graph with at most 19 vertices other than C_n, n ≡ 1, 2 (mod 4), is graceful (Truszczyński 1984;
previous exhaustive bound n ≤ 9, Doma 1991 M.S. thesis via Arumugam–Bagga 2011; `experiments/EXP-004-unicyclic-truszczynski.md`, `experiments/EXP-005-unicyclic.md`). Manuscript: `paper/PAPER_DRAFT.md`.

## 2. Evidence (all in this directory)
| Item | Where |
|---|---|
| Definitions, acceptance criteria | `PROBLEM.md` |
| Per-(property, n) counts, hashes, checker verdicts | `experiments/EXP-001/summary.csv`, `experiments/EXP-001/chunks/`, `experiments/EXP-001/checker_reports/` |
| Byte-identical clean regeneration of all chunks (odd ≤ 23, sem ≤ 22) | `experiments/EXP-003-regeneration-and-deficitary.md`, `experiments/EXP-003/regen_manifest.csv` |
| Independent checker (Rust) | `../shared/verification/tree_label_checker` |
| Search soundness red team | `REPRODUCTION.md` R5, `validation/redteam/` |
| α-deficitary trees with explicit labelings (n ≤ 19) | `experiments/EXP-003/deficitary/`, `experiments/EXP-006-deficitary-n19.md` (second run at n = 19) |
| Unicyclic certificates, two independent runs and checkers | `experiments/EXP-004-unicyclic-truszczynski.md` + `../shared/verification/unicyclic_checker.py` (Python); `experiments/EXP-005-unicyclic.md` + `../shared/verification/unicyclic_checker/` (Rust) |
| Prior-art audit | `PRIOR_ART.md` |
| One-command reproduction | `src/regenerate_exp001.sh WORKDIR` (≈ 4 labeler-hours on 4 cores for n ≤ 23) |

## 3. Questions that need a human expert
1. **Bounds being extended.** Are 17 (C1, Lee–Shan 2002 talk) and 12 (C2, Barrientos) still the best published
   all-tree bounds? Our audit used Gallian 2025, arXiv:2211.04029 and web searches (2026-09-26/27) but not
   MathSciNet/zbMATH or Chinese-language venues.
2. **Definitions.** Is the consecutive-edge-sum characterisation (Figueroa-Centeno–Ichishima–Muntaner-Batle 2001,
   Lemma 1) the accepted equivalent of "super edge-magic" for trees, and is the odd-graceful definition
   (labels in {0..2m−1}, differences {1,3,…,2m−1}) the one in Gnanajothi/Gallian?
3. **α-deficit framing.** Is it acceptable (and not already stated elsewhere) that Brinkmann et al. 2012 plus
   "α ⇒ odd-graceful / super edge-magic" implies both conjectures for all but the α-deficitary trees up to 26 vertices?
   The paper presents the certified lists as the contribution and the deficitary trees as the genuinely new cases.
4. **Truszczyński bound.** Does the 2020 *AKCE* survey of graceful unicyclic graphs (
   doi 10.1080/09728600.2020.1832853), or any other source, report an exhaustive computer verification? We could not
   retrieve it. The previous bound we know of is Doma's n ≤ 9 (1991 thesis, second-hand via Arumugam–Bagga 2011); can
   the thesis be checked? (2026-09-27: the survey is Zbl 1477.05159; its zbMATH review and abstract mention no computer
   verification, but the full text is still unread.)
5. **Venue and scope.** Is a certified verification note (e.g. a short paper with data deposit) publishable on its own,
   or should the three results be combined, or extended further (C1 to 23, C2 to 25)?

## 4. Falsification checks a reviewer can run quickly
* Pick any chunk: `nauty-gentreeg -q -p N RES/MOD | src/labeler MODE 2000000000 SEED | sha256sum` and compare with the
  chunk JSON (seed = N·100003 + 7·RES + MOD).
* Run the checker on a regenerated n (see its README).
* Spot-check lines of `experiments/EXP-003/deficitary/n18.tsv` by hand.

## 5. Not claimed
No structural theorem; no statement about n beyond the certified range; backtrack statistics are heuristic-dependent
and are not properties of the trees.
