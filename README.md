# Claude Wrapped

Your year with Claude as a tap-through story, in the style of a music app's year-end recap.

It's a Claude skill. Ask Claude for "my Claude Wrapped" and it goes through your past chats, memory, data export or Claude Code logs. It finds your first chat of the year, your top projects, top genres, wins, deep cuts and a personality, and builds one shareable page:

- Timed progress bars at the top. Tap right to skip, tap left to go back, hold to pause. Arrow keys and the space bar work on desktop.
- A handmade mixtape look: a cassette intro, cut-out letters, taped polaroids, a spinning CD, a CD insert tracklist, a holographic trading card, sticky notes, ticket stubs, a typed letter, and film grain over everything.
- Album art for every project, generated from its name, so the same project always gets the same cover.
- A recap collage that sums up every story on one page, then a share card with your top 5s and stats.
- **Save image**: renders the share card as a 1080x1920 story image. On a phone it opens the share sheet, so you can save it to your camera roll or post it.
- Real numbers. `stats.py` counts conversations, messages, active days, streaks and your busiest month and hour from your actual data. Claude is told never to make a number up.

## Install

**Claude Code (plugin)**

```bash
claude plugin marketplace add ndunl075/claude-wrapped
claude plugin install wrapped@ndunl075-wrapped
```

Then ask: `make my Claude Wrapped for 2026`, or run `/wrapped:wrapped`.

**Claude Code (just the skill)**

```bash
git clone https://github.com/ndunl075/claude-wrapped.git
cp -r claude-wrapped/skills/wrapped ~/.claude/skills/
```

**Claude apps (claude.ai, desktop, mobile)**

Zip the `skills/wrapped/` folder and upload it as a custom skill in Claude's settings. Then ask Claude for your Claude Wrapped in any chat. It works best with past chat search or memory turned on, or with your data export uploaded to the chat.

## Use it without the skill

```bash
cd claude-wrapped/skills/wrapped
# real numbers from a claude.ai export (Settings > Privacy > Export data)
python3 scripts/stats.py --export ~/Downloads/data-export.zip --year 2026
# or from Claude Code
python3 scripts/stats.py --claude-code ~/.claude/projects --year 2026
# write your stories, then build the page
cp examples/sample.json me.json
python3 scripts/build.py me.json -o my-wrapped.html
```

Open `my-wrapped.html` on your phone, or open `template/wrapped.html` to see the sample.

## Story types

`intro` · `moment` · `count` · `ranked` · `teaser` · `spotlight` · `toplist` · `tracklist` · `personality` · `notes` · `tickets` · `lined` · `letter`, then the automatic `recap` and the `summary` share card. Fields for each are in [SKILL.md](skills/wrapped/SKILL.md).

## Repo layout

```
.claude-plugin/     plugin + marketplace manifests, icon
skills/wrapped/     the skill: SKILL.md, template, scripts, example
```

## Notes

- Everything runs locally. The page is one self-contained HTML file and loads only Google Fonts.
- Not affiliated with Spotify or Anthropic.

MIT licensed.
