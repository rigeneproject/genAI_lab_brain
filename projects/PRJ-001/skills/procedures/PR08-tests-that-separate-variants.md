# Tests that separate close variants (mutation check)

- **Kind:** procedure
- **User:** tester; author of hidden tests
- **Extracted from:** pilot P1 of GenAI_Lab (finding F7)
- **Status:** candidate

1. For every threshold, boundary or constant in the specification, write a test that fails if it moves by one unit (1/20 against 1/21).
2. Generate mutants of the module (constants, comparison operators, off-by-one) and require that the tests reject each one.
3. Report the share of mutants rejected; a suite that rejects fewer than nine in ten is not accepted.
