# Interview Practice

LeetCode solutions, system design writeups, and AI-assisted work.

Each item is one folder. Writeups stay short enough to re-read before an interview. Code is the solution you would defend out loud.

## Tracks

| Track | Path | Contents |
| --- | --- | --- |
| LeetCode | `leetcode/` | Problem, approach, complexity, code |
| System design | `system-design/` | Requirements, API, data model, tradeoffs |
| AI-assisted | `ai-assisted/` | Work done with an AI assistant, plus what you changed and how you checked it |

## Layout

```text
leetcode/<number>-<slug>/
  README.md
  solution.<ext>

system-design/<topic>/
  README.md

ai-assisted/<slug>/
  README.md
  ...artifacts
```

`<number>` is the LeetCode id when one exists (`1-two-sum`). Otherwise use a short slug.

## LeetCode

`leetcode/<number>-<slug>/README.md`:

- Link and one-paragraph problem summary
- Approach (why this, not a tour of every alternative)
- Time and space complexity
- Edge cases you handled
- Code in `solution.<ext>` (Python, TypeScript, or the language the loop used)

## System design

`system-design/<topic>/README.md`:

- Requirements, non-goals, and scale assumptions
- API and data model
- Diagram or component list
- Bottlenecks, failure modes, and the tradeoff you would name first

## AI-assisted

`ai-assisted/<slug>/README.md`:

- Goal
- What the assistant produced
- What you changed and why
- How you verified it (tests, dry run, or a counterexample)

Label the track honestly. A solution you typed after a hint still belongs in `leetcode/` if the code and reasoning are yours. A solution the assistant wrote, or a session you would not have finished alone, belongs in `ai-assisted/`.

## Do not commit

Secrets, credentials, `.env` files, or anything from a current employer that is not yours to publish.
