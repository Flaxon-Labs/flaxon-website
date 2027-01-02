# Use Flaxon with AI

AI tools can know an older Flaxon. Give yours the current documentation before asking for code.

## Give your tool the docs

- [llms.txt](/llms.txt) lists every documentation page.
- [llms-full.txt](/llms-full.txt) holds the core documentation in one file.
- Each documentation page has **Copy as Markdown** and **View Markdown** buttons.

## Add project rules

Copy this into `CLAUDE.md`, `AGENTS.md`, `.cursorrules` or `.github/copilot-instructions.md` in your project:

```text
This project uses Flaxon (Python). Before writing Flaxon code, read
https://flaxon-website.vercel.app/llms-full.txt and check the installed
version with: flaxon version
Do not guess API names. After a change, run the project's tests.
```

## Ask good questions

Say what you want, which file, and what happened. Paste the full error, but never passwords, keys or your `.env` file.

## Check the answer

Read the code, then run `python management.py check` and `python -m pytest` if your project has them.

## MCP server (next release)

`flaxon mcp` is **not in Flaxon 0.4.0**. It arrives with the next release. Then, inside your project:

```bash
flaxon ai:install
```

It writes `AGENTS.md` and `.mcp.json` without replacing your files. Your AI tool can then list routes, describe models, run `check`, and search the API and docs. It cannot edit files or run commands you type. Listing routes or models does import your project, so use it only on code you trust.
