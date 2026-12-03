# Reserve the budget of the complete path

- **Kind:** procedure
- **User:** orchestrator; budget meter
- **Extracted from:** pilot P1 of GenAI_Lab (correction C10)
- **Status:** candidate

1. Before the first call of a step whose value depends on later steps (a build that must still be verified), reserve the estimated cost of the whole path: build, tests, debugging rounds, hidden tests, retrospective.
2. If the reserve does not fit, do not start; close the work as 'not built: budget'.
