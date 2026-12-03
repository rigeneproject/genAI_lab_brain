# Protocol of a model run

- **Kind:** procedure
- **User:** building agent
- **Extracted from:** runs M0 to M9 of GenAI_Lab; the first document
- **Status:** candidate

1. A request, a task, a ledger line for every run.
2. Expectations with numbers in the header of the script before its first execution; outcomes reported as met, met in part, not met, not testable.
3. Every arm of the earlier run kept and reproduced value for value; each arm on its own named random stream.
4. Common random numbers across arms; contrasts paired over replications.
5. Checks that can fail: closed-form checks, rules worked out by hand, null runs.
6. Deviations declared; checks made after a result marked post hoc.
7. Standard library only, bounded sections, output hashed section by section.
