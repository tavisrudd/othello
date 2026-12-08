# Tooling and navigation evidence

This note describes the local tools that organize research context and make it retrievable. It is a workflow description, not evidence that any specific mathematical claim is correct. The repository snapshots below are the provenance basis; line references are to those revisions.

## Source snapshots

| Source | Revision / version | Evidence inspected |
|---|---|---|
| `othello` | `6e0b5efd92d500398befab158b1ac5823cb60a0e` | `notes/task-lifecycle-conventions.md` lines 1–45; `notes/cubic-threefolds/index.org` lines 9–57; workspace `AGENTS.md` complete read |
| `agentic-workflow` | `b0fc7ac87d2913a460972a891bf383991ac98d2a` | `ORG-CARDS.org` lines 1–120 |
| `peregrine` | `3868255df83d9ee3554ccf5579a0112266192b6d` | `README.md` lines 1–100 |
| `asg` | executable `asg`, reported version `0.1.0` | `asg --help`, `asg +search --help`, `asg +show --help` (CLI help, no source commit identified) |

The statements below distinguish **documented behavior** (the cited specification or help text says the tool does this) from **observed use** (the tool was available and its help/selected outputs were inspected during this archaeology). A capability description is not a claim about how often it was used in every research session.

## `c`: cards as the live work register

`c` is a project-local CLI for Org cards. The shared contract says the tool is implemented in Rust and specifies both the card format and the lane scheduling model (`agentic-workflow/ORG-CARDS.org`, lines 8–17). In this checkout, live task cards are stored at `notes/C<ID>/index.org`; lane indexes live under `notes/<lane>/` (`othello/notes/task-lifecycle-conventions.md`, lines 1–6). The lane index connects a bounded overview to the current lane context and related reports. The cubic-threefolds lane index, for example, links findings sections by heading anchor, cards, reports, discovery notes, and the dated handoff (`othello/notes/cubic-threefolds/index.org`, lines 9–37, 45–57).

The card lifecycle gives a compact answer to “what is being worked on, why, and what counts as done?” The documented lifecycle is TODO, NEXT, STARTED, WAITING, DONE, or CANCELLED; selection, prerequisites, priority, and group membership are card-owned rather than inferred from prose (`agentic-workflow/ORG-CARDS.org`, lines 34–70). Commands such as `c <ID>` return a bounded packet, `c show-full <ID>` opens the full card, and `c set` records lifecycle changes; ordinary card content and task headings can link to report files (`othello/notes/task-lifecycle-conventions.md`, lines 20–45). Closing a card records a result note, removes its lane status link, and appends a dated archive-log entry. This makes current work and its disposition discoverable without treating the card registry as a transcript archive.

Cards are one part of a folder, not necessarily the whole record. A typical substantial item has `notes/C<ID>/index.org` as the task contract and one or more `report--<slug>.org` files as dated research records; computational work may also leave explicit data, certificates, scripts, or hashes. The local lifecycle guide explicitly permits substantial write-ups at `notes/C<ID>/report--<slug>.org` (lines 35–40). The selected lane itself demonstrates the navigation pattern: `notes/cubic-threefolds/index.org` links to reports such as `../C1311/report--free-row-generation.org` and to specific report headings (lines 19–32). Folder contents vary by task; the card format does not imply every folder has the same files.

**Observed use in this investigation:** `c` was present in the project environment; its help identifies card listing, bounded brief/full reads, allocation, lifecycle, clock, task-heading, and provenance commands. The local guide and lane entry were read as source material. This establishes available workflow and documented conventions, not a usage count for `c` across all sessions.

## `asg`: targeted retrieval from session history

`asg` queries the AgentsView sessions SQLite database. Its CLI advertises session listing, hybrid lexical/regex/full-text/semantic message search, a live picker, transcript rendering, and output-path lookup. Search can be restricted by project, agent, role, and date; the default roles are user and agent. `asg +show` accepts a session ID with a message index or bounded index range, as well as JSON output. These capabilities were verified from the executable's local help (`asg 0.1.0`, `+search --help` and `+show --help`).

For historical attribution, the useful pattern is search first, then retrieve only the relevant messages or a small neighboring range by session and message index. That supports checking whether a prompt, objection, review request, or route selection was written by the user or an agent. Search snippets and role/timestamp fields provide discovery and chronology cues; targeted message retrieval supplies the actual local context. The repository instructions also warn against rendering a full session into the working context and recommend narrow role/date/session searches or bounded analysis of expanded tool calls (`othello/AGENTS.md`, command-output and source-hygiene section).

**Observed use in this investigation:** only command help was inspected for the tooling description. The wider archaeology uses targeted session retrieval where card/report evidence leaves an attribution or chronology question unresolved. ASG results are an indexed view of retained sessions, not a complete or unbiased record of all thought and work: unrecorded conversations, unavailable sessions, and indexing gaps remain possible. Search hits alone do not establish authorship of a mathematical argument; the message role and surrounding exchange must be checked.

## Org outlines and links: the knowledge graph in ordinary files

The records use Org headings and properties to expose hierarchy, stable heading IDs, dates, lane membership, and lifecycle metadata. They also use ordinary Org links to connect lane indexes, cards, handoffs, findings, and report sections. For example, the cubic lane index links directly to a report heading using `[[file:../C1311/report--octet-shift.org::#theorem][...]]`, to other cards using relative `file:` links, and to the handoff (`othello/notes/cubic-threefolds/index.org`, lines 28–57). This makes the written archive navigable as both an outline (parent/child headings) and a graph (cross-file and cross-section links). Links and outline structure are evidence of intended navigation; they do not prove that every link has been maintained or that all relevant context has been linked.

An Org report can therefore hold hierarchical narrative while linking out to supporting results, reports, code, or exact sections. Stable heading identifiers enable section-level references that survive line-number movement. This is a structural affordance documented by examples in the repository, not a claim that every report has identical organization.

## `peregrine`: fast read-only navigation across the archive

`peregrine` (commands `pere` or `p`) is documented as a terminal viewer for Org, Markdown, and source files with Emacs-style navigation (`peregrine/README.md`, lines 5–13). Its Org and Markdown features include heading/list folding, subtree narrowing, an outline tree, heading search, and working links including `id:` and file-revision links (lines 44–57). It also offers directory/content search, file viewing, and extraction of one heading, anchor, line, or Org ID to stdout (lines 16–35, 80–99). The README states that viewing does not edit files except in explicitly named survey/fix modes (lines 8–12).

This matters in an agent-assisted workflow because the same linked, structured context can be inspected quickly by a person or an agent without starting a full editor. Inference from the documented features: a reader can move from a lane overview to a card, then to a report section, and retrieve a small portion of context for focused review. This does not itself demonstrate that an agent understood the record or selected the right evidence.

**Observed use in this investigation:** the `peregrine` README and source revision were inspected. The tool's local availability or its use in every session was not measured here.

## Interpretation and limits

Together these tools create a practical chain: cards identify scoped work and outcomes; reports retain dated reasoning and evidence; Org links expose relationships among those records; `peregrine` supports fast structured reading; and `asg` can recover targeted session context when the durable records do not settle a question. The chain makes research history inspectable, but the tools do not automatically guarantee complete provenance, correct mathematics, accurate actor attribution, or causal completeness. The chronology and discovery edges in the main packet should therefore be read as source-supported reconstructions, with explicitly marked inferred links and gaps.
