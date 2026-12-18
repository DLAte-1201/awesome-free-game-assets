---
name: free-game-assets
description: Find free game assets (sprites, tilesets, UI, icons, effects, 3D models, textures, sound effects, music, fonts) with a known license. Use when building or prototyping a game that needs art or audio, or when the user asks for free assets, placeholder art, or packs that are safe for a commercial game.
---

# Free game assets

A list of 600+ free packs with the license of each one: https://awesome-free-game-assets.vercel.app

## Steps

1. Decide what the game needs: view (side, top down, isometric, 3D), style (pixel size, low poly, hand drawn), and
   whether the game will be sold.
2. Read https://awesome-free-game-assets.vercel.app/llms.txt, then only the category lists you need. Each line is
   `name | license | what | page`. To filter by code, use `/assets.json`, which has `commercial`, `credit` and
   `redistribute` (true, false, or null when unknown).
3. Pick packs that match each other. Prefer several packs from one creator over a mix of styles, and the same tile size.
4. Open the creator's page of each pick. Confirm the license and that the pack is still free. That page is the final word.
5. Show the user the picks with their license and page. Ask before downloading anything. Many itch.io packs need the
   user to click Download themselves.
6. Add each pack you use to `CREDITS.md`: name, author, license, page.

## License rules

- CC0: use it for anything, no credit needed.
- CC BY: commercial use is fine, a credit line is required.
- CC BY-SA: like CC BY, and edited versions of the asset keep the same license.
- Free, no redistribution: fine inside a game, but do not commit the files to a public repository.
- Free, non-commercial: never in a game that earns money.
- Free, Varies or Check page: read the creator's page first.
