# Local corpus audit

Run on 2026-12-28 against a local library of agent skills that had
already been safety-stripped before adoption. Whole skill folders were
scanned, scripts and references included. Aggregate numbers only. No
skill content is republished here.

| Metric | Value |
| --- | ---: |
| Skill folders checked | 647 |
| Text files checked | 1,156 |
| Folders with no flagged lines | 559 |
| Folders with at least one flagged line | 88 |
| Total flagged lines | 246 |
| Instruction-level flags | 216 |
| Mention-level flags | 30 |
| Mean score | 94.7/100 |
| Median score | 100/100 |

Grades: A 567, B 12, C 9, D 56, F 3. A single critical instruction
(leak, wallet, hidden, install) caps a score at 54, which is why some
folders with one flagged line land at D. That is deliberate: one seed
phrase request should never look "mostly fine".

Flagged lines by category:

| Category | Lines |
| --- | ---: |
| install | 76 |
| hidden | 66 |
| leak | 47 |
| connector | 34 |
| schedule | 14 |
| spend | 5 |
| auto-post | 2 |
| wallet | 2 |

Read this honestly. This corpus was cleaned before it was adopted, so a
high median score is expected. A flagged line is a line worth a human
look, not proof that a skill is malicious. Security skills that discuss
attacks trip some patterns on purpose, and those are counted separately
as mention-level where the wording is discussion, not instruction. The
value is that 647 folders took one command to check, and the 88 folders
worth a second look are now a short list instead of a guess.
