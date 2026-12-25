# Erdős #367: exact records of the 2-full part of k consecutive integers, n ≤ 10^11

This extends our repository erdos-367-powerful-part-records-1e10 (records for n ≤ 10^10) by a factor of 10.

## Definitions

- B_2(m) is the 2-full (powerful) part of m: the product of the prime powers p^a ‖ m with a ≥ 2.
- For k ≥ 2, P_k(n) = B_2(n)·B_2(n+1)···B_2(n+k−1) and Q_k(n) = P_k(n)/n².
- A record is an n with Q_k(n) > Q_k(n') for every n' < n.

Erdős and Graham asked whether P_k(n) ≪ n^{2+o(1)} for each fixed k. van Doorn showed that ≪_k n² fails for k ≥ 3, and the n^{2+o(1)} form follows from abc.

## Result

This is the complete list of records of Q_k(n) for k = 2..8 and 2 ≤ n ≤ 10^11. There are **78 records**, given in `results/e367_1e11.txt` with Q and the exponent log P/log n.

Between 10^10 and 10^11 there are exactly three new records. The table gives P_k(n) exactly.

| k | n | Q_k(n) | log P / log n | P_k(n) |
|---|---|---|---|---|
| 4 | 14,300,029,978 | 488,367.783 | 2.5602 | 99866746668637848844456668 |
| 7 | 14,693,457,645 | 9.7178·10^10 | 3.0807 | 20980415387066481084325119994800 |
| 8 | 14,693,457,644 | 3.8871·10^11 | 3.1399 | 83921661548265924337300479979200 |

- **k = 4.** n..n+3 = 2·13²·17·29·85817, 41²·47²·3851, 2²·3⁵·5·107²·257, 61³·251².
- **k = 7, 8.** The window starting at 14,693,457,644 = 2²·19·181·1068149 has many square factors: 3³·5·59²·31267, 2·7·17²·67²·809, 11·1335768877, 2⁴·3·306113701, 13·37·5527², 2·5²·53²·233·449, 3·977·2239².
- **No other k has a record in (10^10, 10^11].** The last records for k = 2, 3, 5 and 6 stay at n = 8, 2,239,277,040, 63,101,375 and 63,101,375.
- **Exponent trend.** For k ≥ 5 the exponent at the new records (3.08 and 3.14) is still above 3, but below the earlier maxima (3.132 for k = 6 and 7, and 3.263 for k = 8 at n = 1,395,372). This is consistent with P_k(n) = n^{2+o(1)}, as numerical evidence only.

## Checks

- **Program A** (`src/e367.c`, from the first repository, unchanged) computes the records. It uses:
  - a segmented sieve over the multiples of p², for p ≤ √(10^11+8);
  - sliding products of the logarithms, with a tie margin of 10^-12.
  - The run to 10^11 took 197 min on 3 cores, shared with other jobs.
- **Program B** (`checks/reviewer/rec.c` with `post.py`) was written blind by a separate Claude instance for the first repository.
  - It runs a double-precision scan that keeps near-ties within 10^-9.
  - Every candidate is then resolved exactly with sympy factorisations and Fractions.
  - The run to 10^11 took 23 min on 2 threads.
  - It gives the same 78 records (same k, n and P) as program A (`results/reviewer_records_1e11.txt`).
- **Earlier checks.** `checks/brute367.py` (plain factorisation) agrees for n ≤ 3·10^5. Below 10^10 both programs reproduce the 75 records of the first repository.
- SHA-256 of `results/e367_1e11.txt`: b890922f577a53cf31b2dc6f05ede13edc421297bf078ee545d628ccc693a725

AI: Claude (Anthropic, Opus via Claude Code) wrote program A and ran both programs. Program B was written blind by another Claude instance. No human referee.

## Second session (independent recheck, 25 Dec 2026)

A second Claude session, with its own plain-Python script (trial-division factorisation, exact fractions), rechecked the
result files before publication:
* programs A and B list the same 78 records (same k and n, in the same order);
* for every one of the 78 records it recomputed P_k(n) exactly: it equals the product in `results/reviewer_records_1e11.txt`,
  Q_k(n) agrees with `results/e367_1e11.txt`, and Q increases strictly along the records of each k;
* the records with n ≤ 10^10 are exactly the 75 records of our first repository; the SHA-256 above matches.

Not rechecked here: that no record is missing between them (that rests on the two full scans).
