# Source-locked research agent

*[Versión en español](README.es.md)*

## The problem

When you ask an AI to research a topic, it sometimes makes up facts or cites pages it never opened. Checking every claim by hand takes almost as long as doing the research yourself.

## What this does

A research agent for [Claude Code](https://claude.com/claude-code) with **guards** (*hooks*): small Python programs that run automatically every time the agent tries to do something, and can block it.

The rules don't depend on the AI choosing to follow them: the code enforces them.

- It can only read the websites you allow.
- It can only cite pages that actually loaded.
- It can't finish until it has read every required page.
- It can only write to one file: its draft.
- Everything is logged.

So every claim in the summary comes from a page the agent really read. You only check whether it understood the page, not whether it made it up.

## What happens, by example

| The agent tries to… | The guard… |
|---|---|
| Open a website that isn't allowed | Blocks it: "You can only read anthropic.com, claude.com" |
| Read a page that errors, redirects elsewhere or comes back almost empty | Logs it as "not read" |
| Write a link to a page it didn't read into the summary | Blocks it: "You can only cite pages you read" |
| Finish while required pages are missing | Refuses: "These 3 are missing, keep going" |
| Finish 3 times in a row without making progress (e.g. a page never loads) | Lets it finish, but logs it as "review" so it doesn't loop forever |

## Real run

It was used to prepare a technical course on the Claude API, reading Anthropic's official documentation:

| Block | Date | Required pages | Result |
|---|---|---|---|
| 1 | 10 Nov 2026 | 14 | Finished with all pages read and a complete draft |
| 2 | 10 Nov 2026 | 17 | Finished with all pages read and a complete draft |

The block 1 logs, exactly as the code wrote them, are in [`ejemplo-ejecucion-real/`](ejemplo-ejecucion-real/) (in Spanish).

## Automated test

`tests/probar_vigilantes.py` simulates the agent trying to break each rule (opening a disallowed site, citing a page that didn't load, finishing early…) and checks that the guard blocks it. It needs no internet and no Claude. 18 checks:

```
python tests/probar_vigilantes.py
```

## How to use it

You need Claude Code and Python 3.

1. Copy the `.claude` folder into your project.
2. In `.claude/hooks/investigador/config.json`, set the allowed websites and where the draft goes.
3. In `investigacion/actual/paginas-obligatorias.txt`, list the pages it must read, one per line.
4. In `.claude/agents/investigador.md`, describe the topic and what you want written.
5. In Claude Code, give the task to the `investigador` agent.

When it finishes, `investigacion/actual/` holds the page log and the finish log.

## Files

The code and its messages are in Spanish.

| File | What it does |
|---|---|
| `antes_de_leer.py` | Before opening a website: checks it's allowed and logs it as "attempted" |
| `despues_de_leer.py` | After opening it: decides whether it was really read (no error, no redirect, has text) |
| `antes_de_escribir.py` | Before writing: only to the draft, and only with links to pages that were read |
| `antes_de_abrir_archivo.py` | Before opening a file: only the required-pages list and the draft |
| `al_terminar.py` | When it tries to finish: checks everything was read and the draft is complete |
| `comun.py` | Shared pieces used by every guard |
| `config.json` | What changes from one topic to the next |
