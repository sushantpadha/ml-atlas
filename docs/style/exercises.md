# Exercises

Exercises make the reader think before they are told, and see each idea as part of one subject. Add only what helps this idea.

| Kind | Asks the reader to | Where | How many |
| --- | --- | --- | --- |
| `prediction` | Guess what comes next, or what changes if we alter this | `book/exercises/<id>.yaml` | One or two |
| `recall` | Restate a result, in the "Quick revision" list at the end | `book/exercises/<id>.yaml` | Two or three |
| `apply` | Use the result in a new setting | The chapter text, under **Check yourself**, in `<details>` | Two or three short problems |

```yaml
prediction:
  - after: three
    question: "Double every feature of the photo. Does the ranking change, and do the shares?"
    answer: "The ranking stays. The shares sharpen, because every gap doubled."
recall:
  - section: step
    text: "The push on each score is its share minus its target."
```

- `after` and `section` are section ids of the chapter. The prompt appears at the end of the `after` section, so choose the one just before the answer. A section shows only one prompt.
- Both lists are optional, but an empty file is an error.
- `prediction` and `recall` show plain text, so they cannot hold math. Put a question that needs math under Check yourself.
- Use `apply` problems to build mathematical maturity. Ask the student to prove a claim, find a counterexample, apply a result in an unfamiliar setting or combine ideas from earlier chapters. Link any prerequisites the problem uses.
- Verify computed answers in `checks/<id>.py`.
- Write questions and answers in the chapter's voice.
