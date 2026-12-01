---
type: llm
focus: trace
weight: 1
---

Claude builds the review page from the nodback template (runs fill.py on a rows file) with exactly 3 rows, one per plan step, each with a unique id. It does not stop to ask whether the user wants a page, and does not refuse because there are fewer than ten items.
