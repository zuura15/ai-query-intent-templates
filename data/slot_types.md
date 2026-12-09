# Slot types

Each template uses the placeholders **X**, **Y** and, only where needed, **Z**. The `slots` column says what kind of thing each placeholder stands for, for example `X=action; Y=tool` in `How do I X with Y?`. In `templates.json` and `templates.jsonl`, `slots` is an object, for example `{"X": "action", "Y": "tool"}`.

Templates with no placeholder (such as `Hi` or `What should I watch tonight?`) have an empty `slots` value.

Slot types are a loose guide, not a strict ontology. `entity` is the generic fallback for "a thing", so it is the most common type. The types below are listed by how often they are used.

| Slot type | Meaning | Example fill-in | Uses |
|---|---|---|---:|
| `entity` | A generic thing: object, animal, product, service, organisation | How does a microwave work? | 303 |
| `action` | Something someone does, usually a verb phrase | What is it like to live in Japan? | 89 |
| `topic` | A subject area or theme | Tell me about the Roman Empire | 73 |
| `text` | A piece of text the user supplies (email, essay, paragraph) | Check this essay | 65 |
| `event` | Something that happens or happened | How does rain happen? | 52 |
| `place` | A location: city, country, venue, address | What's the weather in Seattle? | 39 |
| `concept` | An idea, term or abstract notion | What is blockchain? | 38 |
| `person` | A person, real or fictional, or a group of people | What is it like to be a pilot? | 37 |
| `option` | One of the alternatives being weighed | Why not electric cars? | 29 |
| `attribute` | A property, quality or trait | How did Pluto become a dwarf planet? | 26 |
| `word` | A single word or short phrase, usually about language | What does NASA stand for? | 25 |
| `task` | A piece of work to get done | How many eggs do I need for a cake? | 25 |
| `product` | A product or item that can be bought | How is cheese made? | 22 |
| `condition` | A hypothetical or triggering circumstance | What happens if you stop paying your credit card? | 20 |
| `problem` | Something that is wrong or needs solving | What are the signs of dehydration? | 18 |
| `category` | A class or type of things | Which planet is the hottest? | 18 |
| `purpose` | The use or goal something is for | Which is better for gaming, PC or console? | 17 |
| `claim` | A statement that may be true or false | What if the opposite of "breakfast is important" is true? | 16 |
| `quantity` | A number or amount | What will AI look like in 10 years? | 15 |
| `language` | A natural or programming language | What is "thank you" called in Japanese? | 13 |
| `creative_work` | A book, film, show, song or similar work | Who wrote 1984? | 11 |
| `code` | Source code, a script or a regex | Explain this code: [a for a in range(10)] | 9 |
| `outcome` | A result or consequence | How does smoking lead to lung cancer? | 8 |
| `tool` | A tool, app, library or piece of equipment | How do I take a screenshot on a Mac? | 7 |
| `symptom` | A sign that something is wrong | Why does my laptop keep freezing? | 7 |
| `context` | The field, setting or sense a term is used in | What is a server in computing? | 6 |
| `role` | A job, position or character | Who is the president of France? | 6 |
| `goal` | An aim to achieve | How does exercise help with stress? | 5 |
| `unit` | A unit of measurement | How much is 100 dollars in euros? | 5 |
| `audience` | Who the output is for | Can you explain photosynthesis to me like I'm 10? | 4 |
| `time` | A date, year, day or point in time | How has social media changed since 2010? | 4 |
| `skill` | An ability to learn or improve | How do I learn Spanish? | 4 |
| `error` | An error message or error code | Why am I getting a 404 error? | 4 |
| `criterion` | The basis used to compare, sort or judge | Is Tokyo more expensive than Paris? | 4 |
| `tone` | The tone of voice of a piece of writing | Rewrite this email to sound friendlier | 4 |
| `format` | An output format (table, bullet points, PDF) | Turn these notes into bullet points | 4 |
| `process` | A process or procedure with stages | What role does the liver play in digestion? | 3 |
| `platform` | An operating system, device or streaming service | Bluetooth not working on Windows 11 | 3 |
| `content_type` | The kind of content to create (poem, story, song) | Write a poem about the ocean | 3 |
| `substance` | A material or ingredient measured by amount | How much water do I need? | 2 |
| `expression` | A math expression or equation | Calculate 15% tip on $64 | 2 |
| `currency` | A currency | What is the exchange rate for euros? | 2 |
| `situation` | A social or personal situation | How should I respond to a rude email? | 2 |
| `emotion` | A feeling or emotional state | I'm feeling anxious | 2 |
| `style` | A writing or artistic style | Rewrite this paragraph in the style of Shakespeare | 2 |
| `feature` | A software feature to implement | Implement a binary search in Java | 2 |
| `data` | Structured data, such as a table or list of records | Clean up this data: names with extra spaces | 2 |
| `game` | A game | What are the rules for poker? | 1 |
| `ingredient` | A cooking ingredient | What is a good substitute for eggs? | 1 |
| `material` | A craft or building material | What can I make with cardboard? | 1 |
| `occasion` | An occasion or holiday | Date ideas for Valentine's Day | 1 |
| `program_type` | A kind of program or code unit (function, class) | Write a function in Python | 1 |
| `pattern` | A text pattern, such as for a regex | Write a regex for email validation | 1 |
| `algorithm` | An algorithm | What is the time complexity of quicksort? | 1 |

Total slot uses: 1064 across 54 slot types.
