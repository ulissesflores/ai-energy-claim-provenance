<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 6. The power-flag count is shown against all submitters, and claims about the tests are narrowed

- Status: accepted
- Date: 2026-12-23

## Context

The README opened with "0 of 170 NVIDIA rows" and Lenovo's 12. Both counts are right, but the frozen ledgers also show
that 31 of 1,956 datacenter rows carry the flag, from two of the 40 names in the `submitter` field. Without that, the usual case may look like an exception. Some claims also went beyond what the tests check:

- The badge, the banner and the text promised a test for each number; changing 187.81 in the READMEs left the tests green.
- The claim table compares values, not the wording of the article.
- Track 2 does not check the country of the Microsoft locations, and Table 15 leaves out locations that *collectively*
  represent less than 1 percent.

## Decision

1. The opening, the banner and the first two cards give the count over all submitters, then NVIDIA's. The `_MaxQ`
   contrast stays, with its limit: a directory name.
2. A test reads the results table of the five READMEs and checks that each row prints the derived numbers. Another
   recounts the flag from the frozen rows.
3. The other sentences say what the checks do.
4. The change log and the roadmap leave the repository; the ADRs and the git history record the changes.

## Alternatives

- **Add the count to `output/results.json`.** Rejected: the per-round counts are already there, and the change would
  need a new seal.

## Consequences

No sealed file changes and the chain hash is the same.
