Write a test only when a defect in the behavior can make it fail. Before you keep a test, say which defect that is. If there is none, delete the test.

A tautological test compares the source with a copy of the source. It still passes when the behavior breaks, and it fails only when someone edits the text. The usual forms:

- An assertion that a rule, a skill or a document contains a sentence.
- An expected value copied from the code or the file under test.
- A hash of a hand-edited file, pinned in the test.
- An assertion on what the test's own setup wrote, or on what its own mock returns.

Run the code instead. Compare its result with a value from another source, such as the input or the specification.
