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
| Read a page with no real text (built with JavaScript), even if the reader's summary is long | Downloads it with code, counts the visible text and logs it as "not read". If the code can't download it, it counts but is logged "not checked by code" |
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

## Experiment: with guards vs without guards (Amazon Bedrock, Dec 2026)

Same agent, same task, same model (`claude-opus-5-5`), same 14 required pages of the Amazon Bedrock User Guide. Two runs **with** the guards and two runs **without** them (the same agent with the `hooks:` block removed). Every claim in the four drafts was checked against the page it cites: first with code (is the link on the list, did the agent open it, do quoted phrases appear verbatim), then by four blind AI reviewers, and the doubtful cases were decided by hand.

| | with-1 | with-2 | without-1 | without-2 |
|---|---|---|---|---|
| Checkable claims | 112 | 166 | 95 | 106 |
| Supported by the page | 111 | 164 | 95 | 105 |
| Partly supported (missing a condition) | 1 | 2 | 0 | 1 |
| Contradicted by the page | 0 | 0 | 1 | 0 |
| Invented pages / pages not read / links off the list | 0 | 0 | 0 | 0 |
| Required pages opened (of 14) | 14 | 14 | 14 | 14 |

The one contradiction: "the table has 20 providers" — it has 19.

**What this shows, honestly:** in these runs the agent without guards also followed the rules, and the quality of what it wrote was the same. The guards did not make the writing better. What they add is a **guarantee enforced by code**, plus a log: every required page was read and only read pages were cited. Without guards, finding out what the agent read meant rebuilding it by hand from the conversation. Two runs per version are too few to claim a quality difference either way. A harder test (more pages, a topic whose documentation changed after the model's training) is planned.

**Who did what:** the claim extraction, the code checks, the blind review and the check of a random sample of 10 "supported" claims (10/10 correct) were done by Claude. The 11 doubtful cases and the conclusion were decided by the author.

Everything is in [`experimento-1-bedrock/`](experimento-1-bedrock/) (in Spanish): the four drafts and logs in `tandas/` (`con` = with guards, `sin` = without), and the review in `revision/RESULTADOS-REVISION.md`. Copies of the AWS pages are not included; the list of URLs is in `paginas-obligatorias.txt`.

**One failed run is included on purpose:** `tandas/con-1-hooks-no-actuaron/` is the first "with guards" run, where the guards did not act at all because the folder had not been trusted (see "The guards don't depend on trusting the folder" below). The agent worked normally and nothing warned about it.

## Automated test

`tests/probar_vigilantes.py` simulates the agent trying to break each rule (opening a disallowed site, citing a page that didn't load, finishing early…) and checks that the guard blocks it. It needs no internet and no Claude. 30 checks:

```
python tests/probar_vigilantes.py
```

## The guards don't depend on trusting the folder

The guards used to live in the agent's own file (`.claude/agents/investigador.md`). Claude Code only runs hooks defined there if the **exact project folder** has been accepted as trusted. If a parent folder was already trusted, **Claude Code doesn't ask again, skips those guards and doesn't warn you**: the agent still works, but with no rules at all. It happened in the first run of the experiment above and again in real use (19 Dec 2026).

**That's why they now live in `.claude/settings.json`**, which Claude Code runs even when only a parent folder is trusted. Every guard goes through `solo_investigador.py`, which reads the call's `agent_type` field and only acts when the call comes from the `investigador` agent; in the main conversation or other agents it does nothing. The automated tests check that the agent file has no guards and that `settings.json` has all of them.

**1-minute check:** ask the agent to open `https://example.com`. If the guards are active, it is blocked with this message (the code's messages are in Spanish): "BLOQUEADO: solo puedes leer estas webs (anthropic.com, claude.com). Has intentado: https://example.com" ("BLOCKED: you can only read these sites … You tried: …"). If it opens the page, the guards are not running.

Sources: Claude Code documentation, [Subagents](https://code.claude.com/docs/en/sub-agents) ("Hooks in subagent frontmatter"), [Hooks](https://code.claude.com/docs/en/hooks) (`agent_type`, `SubagentStop`) and [Permissions](https://code.claude.com/docs/en/permissions) ("What runs before you trust a folder").

## How to use it

You need Claude Code and Python 3.

1. Copy the `.claude` folder into your project, including its `settings.json` (that is where the guards are). If your project already has a `.claude/settings.json`, add these `hooks` to it.
2. In `.claude/hooks/investigador/config.json`, set the allowed websites and where the draft goes.
3. In `investigacion/actual/paginas-obligatorias.txt`, list the pages it must read, one per line.
4. In `.claude/agents/investigador.md`, describe the topic and what you want written.
5. If an allowed site blocks Claude's reader (WebFetch gets a 403 error), add it to `descargar_por_codigo` in `config.json` and run `python traer_fuentes.py` before launching (see below).
6. In Claude Code, give the task to the `investigador` agent.

When it finishes, `investigacion/actual/` holds the page log and the finish log.

## Sites that block Claude's reader

Some official sites (for example investor.gov, from the SEC) return a 403 error to WebFetch but do answer a normal download. For those:

1. `python traer_fuentes.py` downloads, by code, the required pages from the sites in `descargar_por_codigo` and saves each one as text in `fuentes/`, with its original URL on the first line ("FUENTE: …"). First it moves the previous run's draft and logs to `anteriores/<date>/` (nothing is deleted), so every run starts from scratch.
2. The agent **doesn't have to guess each file's name** (it can't list folders): if it tries to open one of those pages with WebFetch, the guard tells it which file to read; if it tries a name that doesn't exist, the guard gives it the list of copies with each one's URL.
3. When it reads the copy with Read, `despues_de_abrir_archivo.py` records the original URL as read. The draft cites the original URL, not the file.

Why: in real use (19 Dec 2026) investor.gov pages returned 403 to WebFetch; and in the first run with copies, the agent couldn't find the files because nothing told it their names.

## Files

The code and its messages are in Spanish.

| File | What it does |
|---|---|
| `antes_de_leer.py` | Before opening a website: checks it's allowed and logs it as "attempted" |
| `despues_de_leer.py` | After opening it: decides whether it was really read (no error, no redirect, has text) |
| `antes_de_escribir.py` | Before writing: only to the draft, and only with links to pages that were read |
| `antes_de_abrir_archivo.py` | Before opening a file: only the required-pages list, the draft and the copies in `fuentes/` |
| `despues_de_abrir_archivo.py` | After reading a copy in `fuentes/`: records its original URL as read |
| `al_terminar.py` | When it tries to finish: checks everything was read and the draft is complete |
| `solo_investigador.py` | Entry point from `settings.json`: runs the guard only for the `investigador` agent |
| `comun.py` | Shared pieces used by every guard |
| `config.json` | What changes from one topic to the next |
| `traer_fuentes.py` (in the root) | Moves the previous run aside and downloads, by code, the pages from sites that block WebFetch |
