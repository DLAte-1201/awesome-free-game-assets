# For AI agents

## Using this list to build a game

Follow [skills/free-game-assets/SKILL.md](skills/free-game-assets/SKILL.md). Do not read the whole README: start from
https://awesome-free-game-assets.vercel.app/llms.txt and open only the category you need.

## Changing this list

- README.md is the only file to edit for packs. `site/assets.json`, `site/llms.txt` and `site/llms/` are built from it.
- Row format: `| [Name](https://creator-page) | What it is, in a few words | License tag |`. Use a tag from the License key.
- Open the page before adding a row. Never guess a license: use `Check page` when it is unclear.
- Link to the creator's page, never a reupload or ripped game files.
- After editing: `python -I tools/check_links.py`, `node tools/build-data.mjs`, then `python tools/thumbs.py` for new thumbnails.
- Commits use Conventional Commits.
