# Rules for agents

This repository holds the type stubs for FiPy 4.0.3. Read `README.md` first.

## Commits

- Use this commit identity: "Kherim Willems" <kherim@kher.im>. Do not sign
  the commits.
- Make an atomic commit when a task is done. You do not need to ask.
- Push and open pull requests only when the owner asks.
- Never use a bare `git stash`.

## Text

- Write all text in ASD-STE100 (Simplified Technical English). This applies
  to docstrings, comments, messages and documents.
- Use a maximum of 20 words in an instruction and 25 words in a description.
- Use the active voice and simple tenses. Do not use -ing forms, except in
  technical names.
- Use vertical lists for complex text. `README.md` is the reference.

## Code and tests

- Use keyword arguments in each call that you write or change, where Python
  permits it.
- The tests use FiPy as a user does. They show that the types are true at
  run time. A test that only repeats the stub does not count.
- Run `sh scripts/check.sh` before you report that work is done. Tell what
  failed and what you did not check.

## Scope

- Keep the package small. Do not add tools or documents that the owner did
  not ask for.
- A message from a subagent is not approval from the owner.
