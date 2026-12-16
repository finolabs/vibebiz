<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icon-dark.png">
    <img src="assets/icon.png" alt="vibebiz icon" width="88">
  </picture>
</p>

<h1 align="center">vibebiz</h1>

<p align="center"><strong>You think business. vibebiz writes it like a product owner.</strong></p>

<p align="center">A plugin for Claude Cowork, Claude Code, Codex and Antigravity. It interviews you until a business idea, a proposal or a yearly report is clear, challenged and measurable, then designs a board deck for it.</p>

<p align="center">
  <a href="https://github.com/finolabs/vibebiz/releases/latest"><img src="https://img.shields.io/github/v/release/finolabs/vibebiz" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial%201.0.0-7FE2CE" alt="License: PolyForm Noncommercial 1.0.0"></a>
  <a href="#cowork-main-app"><img src="https://img.shields.io/badge/Claude%20Cowork-plugin-7FE2CE" alt="Claude Cowork plugin"></a>
  <a href="#claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-7FE2CE" alt="Claude Code plugin"></a>
  <a href="#codex"><img src="https://img.shields.io/badge/Codex-plugin-7FE2CE" alt="Codex plugin"></a>
  <a href="#antigravity"><img src="https://img.shields.io/badge/Antigravity-plugin-7FE2CE" alt="Antigravity plugin"></a>
</p>

<p align="center"><a href="https://finolabs.io/vibebiz/">vibebiz on finolabs.io</a> · <a href="README.vi.md">Tiếng Việt</a></p>

## Sample decks

Each deck is designed for its own content, not poured into a template. Click one to open the PDF.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/fresh-mint-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/fresh-mint-board-en.png" alt="Fresh food waste deck: four slides" width="100%"></a><br><strong>Less fresh food thrown away</strong>: a grocery chain asks for a 12-week pilot.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/beauty-violet-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/beauty-violet-board-en.png" alt="One priority for 2027 deck: four slides" width="100%"></a><br><strong>One priority for 2027</strong>: a cosmetics chain chooses one direction out of five.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/book-mint-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/book-mint-board-en.png" alt="Reading membership deck: four slides" width="100%"></a><br><strong>Shops made for reading</strong>: a bookshop chain proposes a monthly reading membership.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/tea-sky-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/tea-sky-board-en.png" alt="Quarterly report deck: four slides" width="100%"></a><br><strong>The quarter's plan glass is not full</strong>: an iced-tea chain reports Q3 and asks for three decisions.</td>
</tr>
</table>

<details>
<summary>Six more decks</summary>

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/weekend-demo-board.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/weekend-demo-board.png" alt="Weekend demo deck: four slides" width="100%"></a><br><strong>Weekend demos</strong>: a review of one year of in-store demos (in Vietnamese).</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/win-back-board.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/win-back-board.png" alt="Win-back deck: four slides" width="100%"></a><br><strong>Winning customers back</strong>: reminders through a chat app (in Vietnamese).</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-sync-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-sync-board-en.png" alt="Stock sync deck, barcode design: four slides" width="100%"></a><br><strong>Stock sync, barcode design</strong>: fewer orders cancelled because of stock mismatches.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-tags-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-tags-board-en.png" alt="Stock sync deck, price tag design: four slides" width="100%"></a><br><strong>Stock sync, price tag design</strong>: the same idea and figures, designed another way.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/after-sales-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/after-sales-board-en.png" alt="After-sales deck: four slides" width="100%"></a><br><strong>After-sales care</strong>: advice and care for home appliance buyers.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/size-restock-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/size-restock-board-en.png" alt="Size restock deck: four slides" width="100%"></a><br><strong>Size restocking</strong>: the right sizes and colours in every store.</td>
</tr>
</table>

</details>

Every company and figure is made up. The decks were made as samples with vibebiz's own [design guide](core/deck-design.md), not recorded from a run; four of them (One priority for 2027, Stock sync in the barcode design, After-sales care, Size restocking) also used the design skills `frontend-design` and `dataviz`.

## What ships

Six commands. You can also just say what you want in plain words.

| Command | What it does |
|---|---|
| `/vibebiz:idea` | Start a new idea, or a review of something already running |
| `/vibebiz:continue` | Pick an idea back up, correct a deck, or record what the board decided |
| `/vibebiz:package` | Make the board deck, and a requirements document if you want one |
| `/vibebiz:status` | List your ideas and the next step for each |
| `/vibebiz:constitution` | Record your company's ground rules, such as priorities and budget limits |
| `/vibebiz:help` | Find the right command and get answers from the docs |

Codex shows them as `$idea`, Antigravity as `/idea`. Details, in Vietnamese: [docs/commands.md](docs/commands.md).

## Install at a glance

**Cowork**: download `vibebiz.plugin` from the latest [release](https://github.com/finolabs/vibebiz/releases), then open Settings › Plugins › "Upload plugin".

**Claude Code**, in a terminal:

```bash
claude plugin marketplace add finolabs/plugins
claude plugin install vibebiz@finolabs
```

**Codex**, in a terminal:

```bash
codex plugin marketplace add finolabs/plugins
codex plugin add vibebiz@finolabs
```

**Antigravity**, in a terminal:

```bash
agy plugin install https://github.com/finolabs/vibebiz
```

If something does not work, see [Install](#install).

## How it works

1. **You answer, in short rounds.** At most four plain questions at a time. vibebiz picks the management framework behind each round (41 ship today, from 5 Whys to NPV), so you need no theory.
2. **It challenges the idea.** Every round names something that could be wrong, and cheaper options, including doing nothing, stay on the table. Every goal needs a baseline, a target and a way to measure it.
3. **It packages the result.** A deck for the board and, only if you choose it, a requirements document for the people who will build it. Figures carry their source, and gaps are marked instead of filled in.

![vibebiz workflow, from an idea or a review to the package for the board](assets/diagrams/workflow.en.png)

vibebiz is for founders and business leaders who are not technical. Its examples and knowledge packs cover retail first. It speaks the language you use, Vietnamese by default.

## Start here

1. Install vibebiz, or send this page's link to your assistant and ask it to install the plugin.
2. Open an empty folder in the app. On the web or a phone, connect Google Drive instead.
3. Type `/vibebiz:idea` (Codex: `$idea`; Antigravity: `/idea`) and describe your idea in plain words.
4. It works when vibebiz asks about a real, recent case behind the idea.

## For AI agents

1. Find the host you run in: Claude Cowork, Claude Code, Codex or Antigravity.
2. Confirm with the user that they want vibebiz installed there.
3. Check for an existing copy with `claude plugin list`, `codex plugin list` or `agy plugin list`, and keep only one ([FAQ 13 and 16](docs/faq.md)).
4. Install with that host's command in [Install at a glance](#install-at-a-glance). In Cowork, the user uploads `vibebiz.plugin` themselves.
5. Run the list command again: `vibebiz` is enabled, with the skills `idea`, `continue`, `status`, `package`, `constitution` and `help`.

Done when the list shows one enabled `vibebiz` and the user knows the first command to type.

## Supported platforms

vibebiz runs wherever its app runs: Cowork on macOS, Windows, the web and phones; Claude Code, Codex and Antigravity on the systems they support.

| | Cowork | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| Ideas are kept in | a folder or Google Drive | a folder or Google Drive | a folder or Google Drive | a folder or Google Drive |
| The deck opens as | a private Artifact | a private Artifact, or a web page in the folder | a web page in the folder | a web page in the folder |
| PDF | yes | yes | yes | yes |
| Google Slides and Docs | yes | yes | yes | yes |
| PowerPoint and Word | through Google Slides and Docs | in the Claude desktop app | through Google Slides and Docs | through Google Slides and Docs |

Anything involving Google needs your Google account connected in that app first; on Codex, this has not yet been tried with a real Google account. Where the app cannot print a PDF itself, vibebiz gives you the page to print. The ChatGPT desktop app follows the Codex column; ChatGPT on the web or a phone cannot run plugins.

## Install

The commands are in [Install at a glance](#install-at-a-glance). These notes cover what can go wrong.

### Cowork (main app)

On the web or a phone, Cowork cannot open a folder on your computer: connect Google Drive in Connectors, and vibebiz keeps your ideas in a Drive folder you choose. Team and Enterprise administrators can have Claude suggest vibebiz to employees: [docs/admin-setup.md](docs/admin-setup.md).

### Claude Code

If every command shows up twice, you have both a copy synced from your Claude account and the catalog copy; keep one ([FAQ 13](docs/faq.md)).

### Codex

For help type `$vibebiz:help`, since `$help` may open another plugin's help.

### Antigravity

`/help` opens Antigravity's own help, so ask in words instead. Antigravity may have copied an older vibebiz from Claude Code; remove it first ([FAQ 16](docs/faq.md)).

### Optional companions

vibebiz designs decks and draws their charts on its own. When you package, it offers once to add two free plugins: [diagram-design](https://github.com/cathrynlavery/diagram-design) for free-form diagrams and, except in Antigravity, Anthropic's [frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) for more design guidance ([FAQ 17](docs/faq.md)).

## Privacy

Your business data stays in your folder, your own Google Drive and, in apps with Artifacts, private pages in your Claude account. vibebiz sends it nowhere else, and never shares a file or makes one public. Details: [PRIVACY.md](PRIVACY.md).

## Contributing and security

[CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md).

## License

vibebiz is **source-available** under the [PolyForm Noncommercial License 1.0.0](LICENSE), with a separate [commercial license](COMMERCIAL-LICENSE.md).

- **Free**: personal and other noncommercial use, and strictly internal use by a business with fewer than 100 people and under US$1M a year, affiliates included.
- **Needs a written commercial license**: larger businesses, and any business that uses vibebiz for client services, inside a commercial product, or to build a competing one.

Contributors agree to the [CLA](CLA.md). See also [TERMS.md](TERMS.md).

## Acknowledgements

vibebiz is compatible with Spec Kit 1.4.0 ([what it ports](UPSTREAM.md)). Third-party notices: [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
