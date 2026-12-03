# Claude Wrapped

Spotify Wrapped for Claude.

Ask Claude for your Wrapped and it looks back at everything you did with it this year. Then it turns that into a story you tap through on your phone, just like Spotify Wrapped.

## What you get

- **Your first chat of the year**, and what it was about
- **Your top projects** and **top topics**, ranked
- **Your big wins**, your funniest side quests, and your **Claude personality**
- **A recap** of your whole year on one page
- **A share card** you can save to your camera roll and post

Tap the right side to go forward, tap the left side to go back, and press and hold to pause.

Every number comes from your real chats. Claude is told never to make one up.

## How to get it

**Easiest: add it to Claude (no download)**

1. In Claude, go to **Customize**, then **Connectors**. Click **+ Add**, then **Add custom connector**.
2. Name it Claude Wrapped and paste this link: `https://www.usefrontierdigital.com/wrapped/mcp`
3. Start a new chat and type: **Make my Claude Wrapped**

Claude sends you a link to your Wrapped. Everything runs on your own Claude, so it's free. More at [usefrontierdigital.com/wrapped](https://www.usefrontierdigital.com/wrapped).

**Or install it as a skill**

1. **Download the skill:** [wrapped.zip](https://github.com/ndunl075/claude-wrapped/raw/main/wrapped.zip). Don't unzip it.
2. **Open Claude** in the app or at claude.ai, and go to **Customize**, then **Skills**.
3. Click **+**, then **Create skill**, then **Upload a skill**, and choose `wrapped.zip`.
4. Start a new chat and type: **Make my Claude Wrapped**

That's it. It takes a few minutes while Claude goes through your year.

**Not working?** Skills need code execution turned on in your settings. On a work account, an admin may have to turn on Skills for you.

**For the best results:** turn on memory and past chat search in your settings, so Claude can see more of your year. Or, if you downloaded your Claude data from your privacy settings, upload that file into the chat.

## How to save and share it

At the end of your Wrapped, tap **Save image**. On your phone a share sheet opens, where you can tap **Save Image** to put it in your camera roll, or post it straight to Instagram or X.

If a save sheet doesn't open, the picture pops up instead. Press and hold it to save.

## Privacy

Your Wrapped is built only from your own chats, inside your own Claude. Claude leaves out sensitive topics like health, money and relationships unless you ask for them, because the page is meant to be shared.

---

## For developers

**Claude Code (plugin):**

```bash
claude plugin marketplace add ndunl075/claude-wrapped
claude plugin install wrapped@ndunl075-wrapped
```

Then ask `make my Claude Wrapped`, or run `/wrapped:wrapped`. To install just the skill, copy `skills/wrapped` into `~/.claude/skills/`.

**Run it by hand:**

```bash
cd skills/wrapped
python3 scripts/stats.py --export ~/Downloads/data-export.zip --year 2026   # claude.ai export
python3 scripts/stats.py --claude-code ~/.claude/projects --year 2026        # Claude Code logs
cp examples/sample.json me.json   # write your stories here
python3 scripts/build.py me.json -o my-wrapped.html
```

**Story types:** `intro`, `moment`, `count`, `ranked`, `teaser`, `spotlight`, `toplist`, `tracklist`, `personality`, `notes`, `tickets`, `lined`, `letter`, then the automatic `recap` and the `summary` share card. The fields for each are in [SKILL.md](skills/wrapped/SKILL.md).

**Layout:** `.claude-plugin/` holds the plugin and marketplace files. `skills/wrapped/` is the skill. `wrapped.zip` is the same folder zipped for upload. Rebuild it after changes with `cd skills && zip -r ../wrapped.zip wrapped`.

The page is one self-contained HTML file and only loads Google Fonts. Not affiliated with Spotify or Anthropic. MIT licensed.
