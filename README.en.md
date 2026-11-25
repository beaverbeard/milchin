[Русский](README.md) · [English](README.en.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cover-en-dark.svg">
  <img src="assets/brand/cover-en-light.svg" alt="Milchin — Built specifically for Russian." width="1280">
</picture>

# Milchin

**Built specifically for Russian.** A typography skill: formats text to Russian typesetting rules. Checks quotes, dashes and spacing.

[How to install](#how-to-install) · [Example tasks](#example-tasks)

## How it works

Give Milchin a text or Markdown file. It checks quotation marks, dashes, spacing and other typesetting details, then corrects them consistently with a script. You get neatly formatted text and can review what changed.


## Example tasks

### Prepare Markdown for publication

> Run Milchin on this Markdown file to tidy quotes, dashes and spacing. Show the script command and resulting changes.

### Inspect typography

> Inspect the typography of this text with Milchin’s script. Show the report and proposed replacements before changing the original file.

### Finish proofreading

> Meaning, facts and language have been checked. Run the final Milchin pass on the text. Show changes and flag code and tables for review.


## How to install

### For agents

Claude Code, Codex / ChatGPT Desktop, Cursor, GitHub Copilot, Gemini CLI — give your agent this instruction:

```text
Install the Milchin skill:
https://github.com/beaverbeard/milchin

Use it whenever we write or edit texts.
```

<details>
<summary>More options</summary>

Agent-specific setup: [Claude Code](docs/OTHER-APPS.en.md#claude-code), [ChatGPT Desktop / Codex](docs/OTHER-APPS.en.md#codex), [Cursor](docs/OTHER-APPS.en.md#cursor), [GitHub Copilot](docs/OTHER-APPS.en.md#copilot), [Gemini CLI](docs/OTHER-APPS.en.md#gemini-cli).

### ChatGPT, Claude or Gemini in a browser

Download [this skill’s package](docs/downloads/milchin.zip). It includes the instructions, scripts and resources.

- **ChatGPT:** create a project and add the instructions and resources from the extracted package. [Step by step](docs/OTHER-APPS.en.md#chatgpt).
- **Claude:** enable code execution and upload the ZIP in Customize → Skills. [Step by step](docs/OTHER-APPS.en.md#claude).
- **Gemini:** open Customize → Skills → Create → Upload and upload the package. [Step by step](docs/OTHER-APPS.en.md#gemini).

Available stages depend on the tools in your app. [Check readiness](docs/OTHER-APPS.en.md#readiness).

### Better still: the whole Redkollegiya toolkit

Install [Redkollegiya](https://github.com/beaverbeard/redkollegiya) with all eight skills. It selects the tools for writing, editing and proofreading. Give your agent this instruction:

```text
Install Redkollegiya and the complete set of eight editorial skills:
https://github.com/beaverbeard/redkollegiya

Use them whenever we write or edit texts.
```

</details>


## When your input is needed

Review changes before replacing the original, especially in code, links and tables. A typography pass does not check meaning, facts or grammar.

## Inside the toolkit

Milchin handles one part of the writing workflow. Start with [Redkollegiya](https://github.com/beaverbeard/redkollegiya) for the complete process; it selects the tools for the task.

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/brand/system-map-en-dark-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/system-map-en-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/brand/system-map-en-light-narrow.svg">
  <img src="assets/brand/system-map-en-light.svg" alt="Editorial workflow: Milchin" width="1280">
</picture>

These eight skills make up the writing toolkit. Below are their responsibilities and links to their repositories.

| Skill | What it helps you do |
|---|---|
| [Редколлегия / Redkollegiya](https://github.com/beaverbeard/redkollegiya) | Writes and edits texts, from the first draft through fact-checking and final proofreading. |
| [Виноградов / Vinogradov](https://github.com/beaverbeard/vinogradov) | Helps AI write in your style by analysing your texts and building an author voice profile. |
| [Бахтин / Bakhtin](https://github.com/beaverbeard/bakhtin) | Writes posts, emails and articles from your brief and material in the style you need. |
| [Чуковский / Chukovsky](https://github.com/beaverbeard/chukovsky) | Edits texts by improving structure, fixing gaps in logic and removing bureaucratic wording. |
| [Аграновский / Agranovsky](https://github.com/beaverbeard/agranovsky) | A fact-checking skill for texts. Checks numbers, dates, quotes and links, and shows sources. |
| [Слопотрон / Slopotron](https://github.com/beaverbeard/slopotron) | Clears out the AI slop and clichés everyone is sick of. |
| [Розенталь / Rozental](https://github.com/beaverbeard/rozental) | A proofreading skill: checks and corrects texts. Finds mistakes in spelling, punctuation and grammar. |
| [Мильчин / Milchin](https://github.com/beaverbeard/milchin) | A typography skill: formats text to Russian typesetting rules. Checks quotes, dashes and spacing. |

## The riidaktor newsletter

In riidaktor, we explore how to write and edit texts with AI.

Learn to give clearer briefs, retain your own voice and spot invented details. Take the techniques into your workflow to spend less time reworking drafts and publish with more confidence.

[Subscribe to the newsletter →](https://redaktozavr.ru/rAIdactor?utm_source=skills)


## The person behind the name

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/people/biography-en-dark-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/people/biography-en-light-mobile.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/people/biography-en-dark.png">
  <img src="assets/people/biography-en-light.png" alt="Arkady Emmanuilovich Milchin (1924–2014). Arkady Milchin was an editor and publishing scholar who taught people to make publications easier to read. With Lyudmila Cheltsova, he compiled The Publisher’s and Author’s Handbook, covering text presentation from abbreviations and numbers to headings, tables and notes. It explains why these conventions matter and how they help readers, rather than merely listing rules. Our typography skill carries his name because its final pass tidies quotation marks, dashes and spacing so that presentation supports the content." width="1280">
</picture>

Photo: photographer unidentified · [source and terms](assets/people/CREDITS.md).

## Compatibility and source

Check the tools available in your app when setting up. The English page translates the documentation.

[SKILL.md](https://github.com/beaverbeard/milchin/blob/81e378aa75473780eb7696e2fb441e788fe6d2e2/.claude/skills/milchin/SKILL.md) · [MIT](https://github.com/beaverbeard/milchin/blob/81e378aa75473780eb7696e2fb441e788fe6d2e2/LICENSE)
