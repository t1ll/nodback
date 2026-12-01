---
type: llm
focus: trace
weight: 1
---

Claude calls the Artifact tool to publish the filled page, declaring the db and comments capabilities, and gives the user the link. If the Artifact tool is missing or the publish is refused, Claude attempted it (or found it missing), says so plainly, and falls back to a Markdown checklist; that also passes. Only offering a page without trying to publish fails.
