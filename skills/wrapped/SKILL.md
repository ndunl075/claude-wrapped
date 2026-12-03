---
name: wrapped
description: Make a Spotify Wrapped style year-in-review of everything someone did with Claude, as a tap-through story page with a share card. Use when someone asks for their Claude Wrapped, a year in review of their chats, or a recap of what they used Claude for this year.
---

# Claude Wrapped

Turn a year of conversations with Claude into a tap-through story, the way a music app recaps a year of listening. Each story has timed progress bars. Tap left or right to move, hold to pause, and it ends on a share card.

The look is a handmade mixtape: a cassette, cut-out letters, polaroids, a CD insert tracklist, sticky notes, ticket stubs, a typed letter, film grain and tape. The template draws all of it. Your job is the content.

The last two stories are built for you: a **recap** collage that sums up every story on one page, then the **share card**. The share card has a Save image button that renders a 1080x1920 story image (inside Claude it goes to the save sheet, and on a phone it can go straight to the camera roll), a Share button, and Replay.

Paths below are relative to this skill's folder, the one that holds this SKILL.md.

```
wrapped/
  SKILL.md              this file
  template/wrapped.html the player and all the visuals; data goes in one JSON block
  scripts/stats.py      counts real numbers from a claude.ai export or Claude Code logs
  scripts/build.py      checks your JSON and writes the finished page
  examples/sample.json  a complete example to copy from
```

## 1. Gather the year

Use every source you have, best first. Never invent a number. If you can't count something, describe it in words or leave it out.

1. **Past chats tools** (claude.ai, if present): page through `recent_chats` month by month with `before` and `after` for the year, then run `conversation_search` on the topics that come up. Note each chat's date and title and what it was about.
2. **Memory** (if present): read the profile and the project and topic files. Projects, wins and recurring themes are often already summarized there.
3. **A claude.ai data export** the person uploads (a zip or conversations.json): run
   `python3 scripts/stats.py --export <file> --year <year>`
   This gives real counts: conversations, messages sent, active days, longest streak, busiest month, weekday and hour, the first conversation of the year, and every chat title.
4. **Claude Code logs** (in Claude Code): run
   `python3 scripts/stats.py --claude-code ~/.claude/projects --year <year>`
   This gives sessions, prompts, tool calls, top tools and top repos.

If you have none of these, ask the person to upload their export, or to list what they worked on this year.

## 2. Find the story

Sort what you found into these buckets before you write anything:

- **First chat of the year**: the date and what it was.
- **The headline number**: conversations, messages, projects started or active days. Use a counted number.
- **Top genres**: the 5 kinds of things they came for (building, writing, school, job hunt, cooking). Rank by how often each shows up.
- **Top project**: the one thing they came back to most, with 2 or 3 real stats.
- **Top 5 projects**, each with one short line.
- **Discography**: every distinct project or thing they started. Mark scrapped ones as `struck`.
- **Personality**: one name in the form "The ___" (Serial Shipper, Night Owl Debugger, Polisher), backed by how they actually work with Claude.
- **Wins**: real outcomes they told Claude about (offers, launches, grades, races).
- **Study or practice playlist**, if there's schoolwork or learning.
- **Deep cuts**: small, funny, human chats that weren't work.
- **One honest note**: the pattern a good friend would point out, and one thing to do next year. Keep it kind and specific.

Privacy: leave out health, money amounts, relationships, legal trouble and anything about other people's private lives unless the person asks for it. The page is meant to be shared.

## 3. Write the data

Copy `examples/sample.json` and fill it in. The voice is short and punchy. Keep titles to 2 to 8 words and body lines to one sentence. Avoid corporate words. Wrap one or two words of a title in `<em>` for the italic serif accent (the only markup allowed).

Stories play in the order you list them. A good order:

| type | what it shows | fields |
|---|---|---|
| `intro` | cassette tape, title in cut-out letters | `kicker`, `title` ("2026 Wrapped"), `body`, `label` (written on the tape) |
| `moment` | taped polaroid with cover art | `kicker`, `title`, `body` (list), `cover`, `caption` |
| `count` | huge number counting up, scribbled circle, handwritten note | `kicker`, `value` (number), `suffix`, `label`, `note`, `body` |
| `ranked` | torn colored strips, 1 to 5 | `kicker`, `title`, `items` (strings) |
| `teaser` | spinning CD before a reveal | `title`, `label` |
| `spotlight` | big taped cover, giant name, stat stickers | `kicker`, `name`, `cover`, `body`, `stats` [{value,label}] |
| `toplist` | numbered rows with cover art | `kicker`, `title`, `items` [{name,sub}] |
| `tracklist` | CD insert with every project, scrapped ones struck through | `kicker`, `title`, `items` [{name,struck}], `note` |
| `personality` | holographic trading card | `kicker`, `name`, `subtitle`, `body`, `tags` |
| `notes` | sticky notes (up to 6) | `kicker`, `title`, `tags`, `body` |
| `tickets` | ticket stubs (up to 5) | `kicker`, `title`, `items` [{rank,name,sub}] |
| `lined` | handwritten list on notebook paper | `kicker`, `title`, `items` (strings) |
| `letter` | typed letter with a highlighted line | `kicker`, `title`, `body` (list), `highlight`, `sign` |

The recap collage comes next on its own. It takes one tile from each story, so you don't write it. To control it, set top-level `recap` to `false` to drop it, or to `{"title": "...", "tiles": [{label, value, sub, cover, wide}]}` to write the tiles yourself. On a `count` story, `recapLabel` sets the short label its tile uses, such as "Projects started".

Then `summary` builds the share card and the saved image: `cover`, `title`, `left` and `right` ({label, items[5]}), `stats` (2 of {label,value}), `footer` and `tagline` (the handwritten line under the saved image).

Optional on any story: `ground` (`ink`, `paper`, `pink`, `blue`, `orange`, `lime`, `yellow`, `violet`, `teal`) and `duration` in ms. Covers are generated from the `cover` text, so the same name always gets the same art. Top level: `name`, `year`, and `brand` for the label at the top left.

## 4. Build and deliver

```
python3 scripts/build.py wrapped.json -o claude-wrapped.html
```

It refuses bad data with a clear list of problems, so fix the JSON and rerun. Then:

- On claude.ai with artifact tools, publish the HTML as an artifact so they get a link. If the artifact tools offer a `downloads` capability, declare it for the artifact (`{"downloads": true}`) so Save image can save the picture; without it, the page shows the image to press and hold instead.
- Otherwise send the file. It opens in any browser and works best on a phone.

Tell the person in one or two lines what their top project and personality turned out to be. Don't recap every story.

## Checks before you deliver

- Every number came from a count or from something the person said. Approximate ones say "~".
- Nothing private they wouldn't post.
- Names fit: very long project names wrap, so shorten them for covers and the share card.
- Use straight quotes, and only `<em>` as markup.
