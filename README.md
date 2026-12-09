# AI Query Intent Templates

**Version:** 1.0.0 ([changelog](CHANGELOG.md), [releases](https://github.com/zuura15/ai-query-intent-templates/releases))

A flat list of **848 generic question templates** that people use with search engines and AI assistants. Each template uses the placeholders **X**, **Y** and, only where it is really needed, **Z**. Each one is labelled with an **intent** from a fixed set of 30, and says what kind of thing each placeholder stands for (its **slot**), with one filled-in **example**.

```
293. How do I X?   intent: Procedural how-to   slots: X=action   example: How do I reset my router?
```

## Why wording and intent are kept separate

The same intent can be worded many ways, and the same wording can carry different intents. The research behind this list makes that point directly. Its examples, relabelled with this list's intents:

| Query | Intent |
|---|---|
| How does X work? | Explanation & mechanism (research: mechanism explanation) |
| Can you explain how X works? | Explanation & mechanism (research: mechanism explanation) |
| How do I make X work? | Procedural how-to (research: procedural assistance) |
| Why isn't X working? | Troubleshooting |
| How would X work if Y changed? | Hypothetical & counterfactual (research: hypothetical reasoning) |

So each row records the *wording* (the template) and the *intent* separately. Near-duplicate rewordings that differ only by politeness or filler ("Can you X?", "X this") were pruned, but a few common variants that people really use both ways are kept (for example `What is X?` and `What's X?`).

## Contents at a glance

- **848** templates
- **30** intents
- **54** slot types (see [`data/slot_types.md`](data/slot_types.md)); 24 templates have no placeholder
- Formats: CSV, JSON, JSONL, plain text, Markdown

## Intents

| # | Intent | Definition | Templates |
|---:|---|---|---:|
| 1 | Definition | Asks what something is, what it means, or what term to use | 22 |
| 2 | Explanation & mechanism | Asks how something works or how something happened, to understand it | 26 |
| 3 | Causal reasoning | Asks why or what caused something, or why someone would do it | 33 |
| 4 | Consequence & prediction | Asks what happened, will happen, or would result from something | 39 |
| 5 | Hypothetical & counterfactual | Explores imagined, changed or contrary-to-fact scenarios, including challenges to assumptions | 31 |
| 6 | Fact & attribute lookup | Asks for a specific fact or property of a person, thing or event: who, which, features, status | 40 |
| 7 | Quantity, measurement & calculation | Asks for amounts, counts, sizes, prices, rates, or asks to compute something | 44 |
| 8 | Time & schedule | Asks when something is, was, happens, opens or ends, or how long it lasts | 34 |
| 9 | Location & navigation | Asks where something is, how to get there, or what is nearby | 23 |
| 10 | Procedural how-to | Asks for steps or instructions to accomplish a task | 38 |
| 11 | Requirements & prerequisites | Asks what is needed, required or allowed before doing something | 27 |
| 12 | Troubleshooting | Asks why something isn't working and how to fix it | 29 |
| 13 | Comparison | Asks how two or more things differ, resemble each other, or rank against each other | 25 |
| 14 | Choice between options | Asks which of a stated set of options to pick, or either-or questions | 15 |
| 15 | Recommendation | Asks for suggestions of things, products, places or actions | 32 |
| 16 | Opinion, advice & decision | Asks for a judgment, advice, or help deciding what to do, including personal situations | 38 |
| 17 | Verification & fact-checking | Asks whether a claim is true, real, safe or still current, or asks to check something | 26 |
| 18 | Listing & enumeration | Asks for a list or set of items | 26 |
| 19 | Examples & similar items | Asks for examples, instances, or things like something | 13 |
| 20 | Finding resources | Asks where to find, buy, download or watch something | 25 |
| 21 | Summarization & key points | Asks for a summary, TL;DR or the main points of something | 20 |
| 22 | Rewriting & editing | Asks to rewrite, rephrase, correct, shorten or change the tone or format of given text | 25 |
| 23 | Creative writing & generation | Asks to create new content: stories, poems, names, images, prompts, roleplay | 35 |
| 24 | Brainstorming & ideation | Asks for ideas, alternatives or possibilities to explore | 24 |
| 25 | Translation & language | Asks for translation, pronunciation, spelling, grammar, synonyms or usage | 21 |
| 26 | Coding & technical tasks | Asks to write, explain, debug or convert code, queries, formulas or technical configs | 30 |
| 27 | Analysis, evaluation & feedback | Asks for critique, analysis, interpretation, arguments or an assessment of quality | 25 |
| 28 | Planning & organization | Asks for a plan, schedule, itinerary, checklist or structure | 19 |
| 29 | Extraction & structuring | Asks to pull out, sort, tabulate or convert data from given content | 19 |
| 30 | Conversation, clarification & meta | Follow-ups, clarifications, chit-chat, role instructions and questions about the assistant itself | 44 |
| | **Total** | | **848** |

Full definitions: [`data/intents.md`](data/intents.md) · [`data/intents.json`](data/intents.json)

## Downloads

| Format | File | Raw link |
|---|---|---|
| CSV | `data/templates.csv` | [templates.csv](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/templates.csv) |
| JSON | `data/templates.json` | [templates.json](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/templates.json) |
| JSON Lines | `data/templates.jsonl` | [templates.jsonl](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/templates.jsonl) |
| Plain text (one template per line) | `data/templates.txt` | [templates.txt](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/templates.txt) |
| Markdown (flat numbered list) | `data/templates.md` | [templates.md](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/templates.md) |
| Intents (JSON / Markdown) | `data/intents.json`, `data/intents.md` | [intents.json](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/intents.json) · [intents.md](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/intents.md) |
| Slot vocabulary | `data/slot_types.md` | [slot_types.md](https://raw.githubusercontent.com/zuura15/ai-query-intent-templates/main/data/slot_types.md) |

### Columns

| Column | Meaning |
|---|---|
| `id` | Row number, 1–848 |
| `template` | The template, with placeholders X, Y, Z |
| `intent` | One of the 30 intents |
| `slots` | What each placeholder stands for, e.g. `X=action; Y=tool`. An object in JSON/JSONL. Empty when the template has no placeholder. |
| `example` | One natural filled-in instance of the template |

## Sample

| id | template | intent | slots | example |
|---:|---|---|---|---|
| 1 | What is X? | Definition | X=concept | What is blockchain? |
| 23 | How does X work? | Explanation & mechanism (research: mechanism explanation) | X=entity | How does a microwave work? |
| 293 | How do I X? | Procedural how-to | X=action | How do I reset my router? |
| 358 | Why isn't X working? | Troubleshooting | X=entity | Why isn't my Wi-Fi working? |
| 387 | X vs Y | Comparison | X=entity; Y=entity | iPhone vs Android |
| 428 | Best X for Y | Recommendation | X=product; Y=purpose | Best laptop for video editing |
| 130 | If X is Y, why not Z? | Hypothetical & counterfactual | X=entity; Y=attribute; Z=option | If the Earth is round, why not dig a tunnel through it? |
| 610 | Rewrite X to sound Y | Rewriting & editing | X=text; Y=tone | Rewrite this email to sound friendlier |
| 691 | Translate X to Y | Translation & language | X=text; Y=language | Translate "good morning" to Spanish |
| 844 | Quiz me on X | Conversation, clarification & meta | X=topic | Quiz me on world capitals |

## Sources

The templates were informed by the taxonomies, datasets and studies collected in a research thread on question templates and query intent. Each source below is one that appears in that research, with what it contributed.

| Source | What it contributed |
|---|---|
| [Graesser–Person question taxonomy (1994) — *What Is a Good Question?*](https://www.researchgate.net/publication/285867024_What_is_a_good_question) · [templates in *Evaluation of a Question Generation Approach*](https://pmc.ncbi.nlm.nih.gov/articles/PMC6302838/) · [Design taxonomy for question-asking (2020)](https://doi.org/10.1007/S11423-020-09738-9) | The closest academic framework: 16 question categories with generic frames (verification, definition, comparison, causal antecedent/consequence, procedural, enablement, expectation, judgmental, and more), which seeded many intents. |
| [An Intent Taxonomy for Questions Asked in Web Search (2021)](https://doi.org/10.1145/3406522.3446027) | 16 search-oriented intents (advice, attribute, calculation, list, location, quantity, reason, temporal, verification, weather, …) used to shape the search-style intents. |
| [Eris question taxonomy (2004) — LLM classification study (2026)](https://www.cambridge.org/core/journals/ai-edam/article/evaluating-the-performance-of-large-language-models-in-taxonomic-classification-of-questions-in-verbal-protocols-of-design/C354297FB0A05B03DF61B5857F4BDAD5) | Low-level, deep-reasoning and generative question families; motivated the hypothetical, counterfactual and "what other approaches" templates. |
| [GooAQ — AllenAI](https://github.com/allenai/gooaq) · [paper](https://aclanthology.org/2021.findings-emnlp.38/) | 5M+ Google questions with opening-phrase frequencies ("How to", "How many", "What is", "What are"), which guided which search-style stems to include. |
| [WildChat-2k-TypeTopic](https://huggingface.co/datasets/dpaleka/WildChat-2k-TypeTopic) · [WildChat-1M](https://huggingface.co/datasets/allenai/WildChat-1M) | Real ChatGPT prompts by task type (knowledge recall, creative, explanation, problem solving, list generation, rewriting) and conversational follow-ups. |
| [Infinity-Chat / Artificial Hivemind (2025)](https://github.com/liweijiang/artificial-hivemind) · [paper](https://arxiv.org/abs/2510.22954) | 26K open-ended LLM queries in 17 fine-grained categories (concept explanation, hypothetical scenarios, brainstorming, creative generation). |
| [Quora Question Pairs — Kaggle](https://www.kaggle.com/competitions/quora-question-pairs) | Pairs of differently worded but similar questions; a reminder that wording and intent are separate and that rewordings should not be counted as new templates. |
| [Google Natural Questions](https://github.com/google-research-datasets/natural-questions) | 300K+ real Google questions, as background on natural search phrasing. |
| [Search Queries by Topic](https://huggingface.co/datasets/oswinai/search-queries-by-topic) | Questions, comparisons and search modifiers across 354 topics. |
| [Google vs. Gemini Search Dataset](https://github.com/rag24/AIO) | Comparison of traditional and generative search queries. |
| [Large QA Datasets](https://github.com/ad-freiburg/large-qa-datasets) | Index of publicly available question-answering datasets. |
| [How People Use ChatGPT — OpenAI & NBER (2025)](https://www.nber.org/papers/w34255) · [OpenAI data](https://openai.com/signals/data/) · [taxonomy extracts](https://github.com/hanfang/chatgpt-usage-taxonomies) | Asking (49%), Doing (40%) and Expressing (11%) split of 1.5M conversations; motivated the output-seeking intents (writing, rewriting, summarising, coding) and flagged that "expressing" use is under-represented here. |
| [A New Taxonomy of Web Search: Search Intent in the AI Era (2026)](https://doi.org/10.1145/3772318.3791050) | Knowledge-seeking, guidance-seeking and output-seeking, a grouping that spans search engines and generative AI. |
| [The World's Most Popular Questions — Martin Krzywinski](https://mk.bcgsc.ca/topquestions/method.mhtml) | Combining question stems with common verbs to generate autocomplete questions: a combinatorial view of templates. |
| [Learning Search Engine Specific Query Transformations (2001)](https://archives.iw3c2.org/www10/cdrom/papers/348/index.html) | Extracting recurring domain-independent question phrases from the beginnings of queries. |

## Method

1. **Intents first.** A fixed set of 30 intents was defined from the taxonomies above, keeping wording and intent as separate dimensions.
2. **Draft templates.** About 1,725 candidate templates were drafted, covering search-style fragments ("best X for Y", "X vs Y", "X near me"), conversational AI asks ("Rewrite X to sound Y"), reasoning, procedural, troubleshooting, prediction, creative, coding, planning and follow-up patterns.
3. **Prune.** Exact duplicates were removed by normalising text (lowercase, punctuation stripped). Three passes of review then removed near-duplicate rewordings, politeness variants and same-structure verb swaps, bringing the list to **848**.
4. **Dedupe check.** A script compared all pairs on normalised text and on a version with filler words removed, and flagged pairs at 0.90 similarity or above. The flagged pairs were reviewed by hand, and each was kept only where the meaning, tense, negation or number of placeholders differs.
5. **Slots and examples.** Each placeholder was given a slot type from a small vocabulary, and each template got one filled-in example. A script checks that every placeholder in a template has a slot type.

**Important:** the templates were **written by an AI together with the user**, informed by these taxonomies. They were **not mined or frequency-ranked from a dataset**.

## Rebuilding the other formats

\`data/templates.csv\` is the source of truth. To regenerate the JSON, JSONL, text, Markdown and intent files:

\`\`\`bash
python3 scripts/build.py
\`\`\`

The script also fails if any placeholder lacks a slot type.

## Known gaps

- **No frequency ranking.** The templates are not ordered by how often people use them. Ranking would need counts from large real-query datasets such as GooAQ or WildChat.
- **Emotional or companion use is thin.** Only a couple of templates cover feelings or personal reflection, even though the NBER/OpenAI study puts "Expressing" at about 11% of ChatGPT conversations.
- **Nothing multimodal, voice or non-English.** There are no templates for asking about an uploaded image, spoken requests, or phrasing in other languages.
- **Slot types are approximate.** They are a loose guide; \`entity\` is a broad fallback.

## Contributing

Issues and pull requests are welcome, for example to add missing templates, fix an intent or slot label, or improve an example. Please edit \`data/templates.csv\` and run \`python3 scripts/build.py\` so all formats stay in sync, and keep new templates genuinely distinct rather than rewordings.

## License

The data and documentation in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [\`LICENSE\`](LICENSE).
