# AI workflow and evidence status

Tool: Codex desktop. Session date: 2026-12-04. The exact model identifier is not
visible in the exported conversation. No subscription was bought for this work.

The owner's actual instruction, after agreeing the plan, was `начинай`.
The owner then supplied name, major, course, school and Ruslan CV.pdf. The agent
used the assignment, accepted plan, privacy boundaries, CV and repository files
as context. Source CV hyperlinks were extracted rather than invented.

## Preserved evidence

`ai/conversation.json` contains the actual available user/assistant messages,
including the detailed planning response. It explicitly excludes tool calls,
tool outputs and hidden reasoning. It is an in-progress conversation snapshot,
not a complete six-exchange technical transcript.

The first usable implementation is preserved in Git commit `1fa00c8`. Its full
source can be recovered with `git archive 1fa00c8 outputs/02_Source`. Subsequent
fixes are preserved in meaningful commits. Tests, actual browser results,
external-link responses and the review decisions are separate evidence files.

## Coverage register

| Activity | Output used | Verification | Transcript state |
| --- | --- | --- | --- |
| Planning | Requirements, two iterations, scope and submission plan | Assignment PDF and baseline tests | Planning text preserved |
| Implementation | Static builder, original layout, RU/KK/EN pages | 20 Python tests and browser flows | Commands/source in Git; full exchange export needed |
| Testing | Browser scenarios and traceability | Actual Chromium and WebKit execution | Full prompt/response exchange needed |
| Debugging | Contrast issue, WebKit shortcut and route assertion | Focused measurements and reruns | Full prompt/response exchange needed |
| Refactoring | Shared content, locale rendering and release test | Build and no-script tests | Full prompt/response exchange needed |
| Review | Three accepted findings, corrected finding and rejected remedy | docs/review.md and browser results | Full prompt/response exchange needed |

## Before submission

Export the actual complete conversations from the AI tool, including exact
prompts and full responses for at least six meaningful exchanges covering the
required activities. Include tool/model/date, output used, problems, changes and
verification. Do not transform this coverage register into invented dialogues.
The provided 03_AI_Evidence.pdf is a clearly labelled draft register and available
conversation snapshot, not a claim that this requirement is complete.
