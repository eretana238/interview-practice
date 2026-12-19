# Interview Practice

LeetCode solutions, system design writeups, behavioral stories, and AI-assisted work.

Each item is one folder. Writeups stay short enough to re-read before an interview. Code is the solution you would defend out loud.

## Tracks

| Track | Path | Contents |
| --- | --- | --- |
| LeetCode | `leetcode/` | Problem, approach, complexity, code |
| System design | `system-design/` | Requirements, API, data model, tradeoffs |
| Behavioral | `behavioral/` | Question, story, and the line you want to land |
| AI-assisted | `ai-assisted/` | Work done with an AI assistant, plus what you changed and how you checked it |

## Layout

```text
leetcode/<number>-<slug>/
  README.md
  solution.<ext>

system-design/<topic>/
  README.md

behavioral/<slug>/
  README.md

ai-assisted/<slug>/
  README.md
  ...artifacts
```

`<number>` is the LeetCode ID padded to at least four digits (`0001-two-sum`). Otherwise use a short slug.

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

## Behavioral

`behavioral/<slug>/README.md`:

- The question in the form an interviewer asks it
- Story in situation, task, action, result — short enough to say in about two minutes
- One concrete outcome (a number, a decision, or what changed)
- The line you want to land, what you would cut if they interrupt, and which other questions this story also answers

One story per folder. Slug is the story, not the question (`shipped-late-migration`, not `tell-me-about-a-time`).

## AI-assisted

`ai-assisted/<slug>/README.md`:

- Goal
- What the assistant produced
- What you changed and why
- How you verified it (tests, dry run, or a counterexample)

Label the track honestly. A solution you typed after a hint still belongs in `leetcode/` if the code and reasoning are yours. A solution the assistant wrote, or a session you would not have finished alone, belongs in `ai-assisted/`.

## Do not commit

Secrets, credentials, `.env` files, or anything from a current employer that is not yours to publish.
