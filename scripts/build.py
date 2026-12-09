#!/usr/bin/env python3
"""Regenerate all data formats from data/templates.csv.

Usage: python3 scripts/build.py
Reads  data/templates.csv  (columns: id, template, intent, slots, example)
Writes data/templates.json, data/templates.jsonl, data/templates.txt,
       data/templates.md, data/intents.json, data/intents.md
and checks that every placeholder (X, Y, Z) in each template has a slot type.
"""
import csv, json, os, re, sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

INTENT_DEFINITIONS = OrderedDict([
    ("Definition", "Asks what something is, what it means, or what term to use"),
    ("Explanation & mechanism", "Asks how something works or how something happened, to understand it"),
    ("Causal reasoning", "Asks why or what caused something, or why someone would do it"),
    ("Consequence & prediction", "Asks what happened, will happen, or would result from something"),
    ("Hypothetical & counterfactual", "Explores imagined, changed or contrary-to-fact scenarios, including challenges to assumptions"),
    ("Fact & attribute lookup", "Asks for a specific fact or property of a person, thing or event: who, which, features, status"),
    ("Quantity, measurement & calculation", "Asks for amounts, counts, sizes, prices, rates, or asks to compute something"),
    ("Time & schedule", "Asks when something is, was, happens, opens or ends, or how long it lasts"),
    ("Location & navigation", "Asks where something is, how to get there, or what is nearby"),
    ("Procedural how-to", "Asks for steps or instructions to accomplish a task"),
    ("Requirements & prerequisites", "Asks what is needed, required or allowed before doing something"),
    ("Troubleshooting", "Asks why something isn't working and how to fix it"),
    ("Comparison", "Asks how two or more things differ, resemble each other, or rank against each other"),
    ("Choice between options", "Asks which of a stated set of options to pick, or either-or questions"),
    ("Recommendation", "Asks for suggestions of things, products, places or actions"),
    ("Opinion, advice & decision", "Asks for a judgment, advice, or help deciding what to do, including personal situations"),
    ("Verification & fact-checking", "Asks whether a claim is true, real, safe or still current, or asks to check something"),
    ("Listing & enumeration", "Asks for a list or set of items"),
    ("Examples & similar items", "Asks for examples, instances, or things like something"),
    ("Finding resources", "Asks where to find, buy, download or watch something"),
    ("Summarization & key points", "Asks for a summary, TL;DR or the main points of something"),
    ("Rewriting & editing", "Asks to rewrite, rephrase, correct, shorten or change the tone or format of given text"),
    ("Creative writing & generation", "Asks to create new content: stories, poems, names, images, prompts, roleplay"),
    ("Brainstorming & ideation", "Asks for ideas, alternatives or possibilities to explore"),
    ("Translation & language", "Asks for translation, pronunciation, spelling, grammar, synonyms or usage"),
    ("Coding & technical tasks", "Asks to write, explain, debug or convert code, queries, formulas or technical configs"),
    ("Analysis, evaluation & feedback", "Asks for critique, analysis, interpretation, arguments or an assessment of quality"),
    ("Planning & organization", "Asks for a plan, schedule, itinerary, checklist or structure"),
    ("Extraction & structuring", "Asks to pull out, sort, tabulate or convert data from given content"),
    ("Conversation, clarification & meta", "Follow-ups, clarifications, chit-chat, role instructions and questions about the assistant itself"),
])


def parse_slots(s):
    out = OrderedDict()
    for part in filter(None, (p.strip() for p in s.split(";"))):
        k, v = part.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def placeholders(t):
    return set(re.findall(r"\b([XYZ])\b", t))


def main():
    with open(os.path.join(DATA, "templates.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    errors = []
    for r in rows:
        ph = placeholders(r["template"])
        sl = set(parse_slots(r["slots"]))
        if ph != sl:
            errors.append(f"id {r['id']}: placeholders {sorted(ph)} vs slots {sorted(sl)}")
        if r["intent"] not in INTENT_DEFINITIONS:
            errors.append(f"id {r['id']}: unknown intent {r['intent']!r}")
    if errors:
        print("\n".join(errors)); sys.exit(1)

    objs = [{"id": int(r["id"]), "template": r["template"], "intent": r["intent"],
             "slots": parse_slots(r["slots"]), "example": r["example"]} for r in rows]

    with open(os.path.join(DATA, "templates.json"), "w", encoding="utf-8") as f:
        json.dump(objs, f, ensure_ascii=False, indent=2); f.write("\n")
    with open(os.path.join(DATA, "templates.jsonl"), "w", encoding="utf-8") as f:
        for o in objs: f.write(json.dumps(o, ensure_ascii=False) + "\n")
    with open(os.path.join(DATA, "templates.txt"), "w", encoding="utf-8") as f:
        for o in objs: f.write(o["template"] + "\n")
    with open(os.path.join(DATA, "templates.md"), "w", encoding="utf-8") as f:
        f.write(f"# Question templates ({len(objs)})\n\n")
        f.write("Flat numbered list. Format: `template — intent`.\n\n")
        for o in objs: f.write(f"{o['id']}. {o['template']} — {o['intent']}\n")

    counts = Counter(o["intent"] for o in objs)
    intents = [{"intent": k, "definition": v, "count": counts[k]} for k, v in INTENT_DEFINITIONS.items()]
    with open(os.path.join(DATA, "intents.json"), "w", encoding="utf-8") as f:
        json.dump(intents, f, ensure_ascii=False, indent=2); f.write("\n")
    with open(os.path.join(DATA, "intents.md"), "w", encoding="utf-8") as f:
        f.write(f"# Intents ({len(intents)} intents, {len(objs)} templates)\n\n")
        f.write("| # | Intent | Definition | Templates |\n|---:|---|---|---:|\n")
        for n, it in enumerate(intents, 1):
            f.write(f"| {n} | {it['intent']} | {it['definition']} | {it['count']} |\n")
        f.write(f"| | **Total** | | **{len(objs)}** |\n")
    print(f"OK: {len(objs)} templates, {len(intents)} intents; all placeholders have slot types.")


if __name__ == "__main__":
    main()
