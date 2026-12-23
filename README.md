# Awesome Free Game Assets

[![Free Game Assets](site/og.png)](https://awesome-free-game-assets.vercel.app)

**Browse the gallery with previews, search and license filters: [awesome-free-game-assets.vercel.app](https://awesome-free-game-assets.vercel.app)**

A checked list of 600+ free game assets from itch.io, GitHub and the wider web: characters, monsters, tilesets,
items, effects, 3D models, textures, sound effects, music, fonts and the tools to make your own.

This repo links to the original pages. It does not host anyone's files: most free packs forbid redistribution, and the
creators deserve the page views. Every entry shows its license, so you know at a glance what you can ship.

Found something good? [Suggest a pack](https://github.com/loocnguyn/awesome-free-game-assets/issues/new?template=suggest-a-pack.yml) or read [CONTRIBUTING.md](CONTRIBUTING.md) and open a pull request.
New here? Pick a [good first issue](https://github.com/loocnguyn/awesome-free-game-assets/labels/good%20first%20issue).

## Use it with an AI agent

**Any agent** (Claude Code, Cursor, Codex and others): paste this into the chat.

```
Use https://awesome-free-game-assets.vercel.app/llms.txt to find free assets for this game.
```

The agent reads a short plain text list per category instead of this whole page.

**Claude Code**: install the skill once, and Claude can use the list on its own whenever a game needs art or audio.

macOS, Linux or Git Bash:

```bash
mkdir -p ~/.claude/skills/free-game-assets
curl -fsSL https://raw.githubusercontent.com/loocnguyn/awesome-free-game-assets/main/skills/free-game-assets/SKILL.md -o ~/.claude/skills/free-game-assets/SKILL.md
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills\free-game-assets" | Out-Null
Invoke-WebRequest -UseBasicParsing https://raw.githubusercontent.com/loocnguyn/awesome-free-game-assets/main/skills/free-game-assets/SKILL.md -OutFile "$HOME\.claude\skills\free-game-assets\SKILL.md"
```

Then ask for what you need, or type `/free-game-assets`:

```
/free-game-assets 16x16 top down dungeon tiles, a hero and sword sounds, for a game I will sell
```

The skill picks packs that fit together, checks each license on the creator's page, asks before downloading, and keeps a
`CREDITS.md`. The pack list is read from the website, so it is always current. Run the install command again to update
the skill itself.

**Your own tools**: [assets.json](https://awesome-free-game-assets.vercel.app/assets.json) has every pack with
`commercial`, `credit` and `redistribute` set to true, false, or null when the creator's page must be read.

## Contents

- [License key](#license-key)
- [Big libraries](#big-libraries)
- [Browse itch.io](#browse-itchio)
- [2D characters and heroes](#2d-characters-and-heroes)
- [2D tilesets and environments](#2d-tilesets-and-environments)
- [Effects and particles](#effects-and-particles)
- [Icons and UI](#icons-and-ui)
- [3D models](#3d-models)
- [Textures and HDRIs](#textures-and-hdris)
- [Sound effects](#sound-effects)
- [Music](#music)
- [Fonts](#fonts)
- [Tools to make your own](#tools-to-make-your-own)
- [Other curated lists](#other-curated-lists)

## License key

| Tag | What it means |
|---|---|
| **CC0** | Public domain. Use, edit, sell and share it. No credit needed. |
| **CC BY** | Use it anywhere, including commercial games, but you must credit the author. |
| **CC BY-SA, credit required** | Use it anywhere with credit, and share your edits of the asset under the same license. |
| **Free, no redistribution** | Free for your games, including commercial ones, but you may not share or resell the files themselves. |
| **Free, non-commercial** | The free version is for non-commercial projects only. A paid version usually allows commercial use. |
| **Free** | Free to use, mostly tools and software. Read the page for the exact terms. |
| **Varies** | A library with many authors. Check the license of each asset. |
| **Check page** | Read the license on the creator's page before you use it. |

Licenses change. The creator's page is always the final word.

## Big libraries

| Name | What | License |
|---|---|---|
| [Kenney](https://kenney.nl/assets) | Thousands of 2D, 3D, UI and audio assets in a clean, consistent style | CC0 |
| [OpenGameArt](https://opengameart.org) | Community library of art, music and sound | Varies |
| [CraftPix freebies](https://craftpix.net/freebies/) | Free 2D sprites, tilesets, GUI and backgrounds | Check page |
| [Brackeys](https://brackeys.itch.io) | 2D platformer, 3D and audio starter bundles | Check page |
| [Fab free assets](https://www.fab.com/search?is_free=1) | Free 3D models, Megascans materials, environments and audio | Varies |
| [GameDev Market](https://www.gamedevmarket.net) | Game asset store with free 2D, 3D, GUI and audio sections | Free, no redistribution |
| [Godot Asset Library](https://godotengine.org/asset-library/asset) | Community plugins, materials, shaders, templates and demo assets | Varies |
| [Reiner's Tilesets](https://www.reinerstilesets.de) | Isometric 2D sprites, tilesets, 3D meshes, textures and sounds | Check page |
| [Screaming Brain Studios](https://screamingbrainstudios.com) | Seamless textures, isometric and top-down tiles, backgrounds and UI | Check page |
| [Unity Asset Store (Free)](https://assetstore.unity.com/top-assets/top-free) | Free 3D models, 2D sprites, audio, shaders and tools | Check page |

## Browse itch.io

itch.io holds the largest pile of free indie assets. These filtered views show only free packs.

| View | Link |
|---|---|
| All free assets | [itch.io/game-assets/free](https://itch.io/game-assets/free) |
| CC0 assets only | [itch.io/game-assets/assets-cc0](https://itch.io/game-assets/assets-cc0) |
| Pixel art | [tag-pixel-art](https://itch.io/game-assets/free/tag-pixel-art) |
| Sprites | [tag-sprites](https://itch.io/game-assets/free/tag-sprites) |
| Tilesets | [tag-tileset](https://itch.io/game-assets/free/tag-tileset) |
| User interface | [tag-user-interface](https://itch.io/game-assets/free/tag-user-interface) |
| 3D | [tag-3d](https://itch.io/game-assets/free/tag-3d) |
| Sound effects | [tag-sound-effects](https://itch.io/game-assets/free/tag-sound-effects) |
| Music | [tag-music](https://itch.io/game-assets/free/tag-music) |
| Fonts | [tag-fonts](https://itch.io/game-assets/free/tag-fonts) |

## 2D characters and heroes

| Name | What | License |
|---|---|---|
| [LuizMelo](https://luizmelo.itch.io) | Detailed animated pixel heroes, wizards, warriors and bosses | CC0 |
| [Animated Pixel Hero](https://rvros.itch.io/animated-pixel-hero) | Side view adventurer with full move set | Free, no redistribution |
| [Mana Seed character base](https://seliel-the-shaper.itch.io/character-base) | Top down farming RPG character with outfits (free demo) | Free, no redistribution |
| [Pixel Frog: Pixel Adventure](https://pixelfrog-assets.itch.io/pixel-adventure-1) | Cute platformer heroes, enemies, traps and terrain | CC0 |
| [Pixel Frog: Kings and Pigs](https://pixelfrog-assets.itch.io/kings-and-pigs) | Platformer king, pig enemies and castle tiles | CC0 |
| [Penusbmic](https://penusbmic.itch.io) | Dark fantasy and sci-fi characters and monsters | Check page |
| [Elthen](https://elthen.itch.io) | Animated pixel monsters and creatures | Check page |
| [Clembod](https://clembod.itch.io) | Animated pixel bosses and enemies | Check page |
| [Ansimuz](https://ansimuz.itch.io) | Gothicvania and other platformer sets with characters and enemies | Varies |
| [Ninja Adventure](https://pixel-boy.itch.io/ninja-adventure-asset-pack) | Top down heroes, monsters, tiles, sounds and music in one pack | CC0 |
| [The Adventurer (female)](https://sscary.itch.io/the-adventurer-female) | Animated side view heroine with attacks | Free, no redistribution |
| [Elementals: Fire Knight](https://chierit.itch.io/elementals-fire-knight) | Flashy animated fire knight with skill effects | CC BY |
| [Tiny RPG Character Pack](https://zerie.itch.io/tiny-rpg-character-asset-pack) | Small animated RPG heroes and enemies | Free, no redistribution |
| [Pipoya Nekonin characters](https://pipoya.itch.io/pipoya-free-rpg-character-sprites-nekonin) | RPG Maker style cat folk characters | Free, no redistribution |
| [Free Tiny Hero Sprites](https://free-game-assets.itch.io/free-tiny-hero-sprites-pixel-art) | Small animated pixel heroes | Check page |
| [Modular Vector Characters](https://rgsdev.itch.io/free-cc0-modular-animated-vector-characters-2d) | Mix and match animated vector characters | CC0 |
| [Free Robot Warfare Pack](https://mattwalkden.itch.io/free-robot-warfare-pack) | Animated robots, mechs and projectiles | CC0 |
| [Universal LPC Character Generator](https://sanderfrenken.github.io/Universal-LPC-Spritesheet-Character-Generator/) | Build your own RPG character sheet in the browser | CC BY-SA, credit required |
| [2-Bit Doodle People (Buch)](https://opengameart.org/content/2-bit-doodle-people) | Retro 4-color pixel characters | CC0 |
| [2D Top-Down Character Template (Zegley)](https://zegley.itch.io/2d-pixel-art-top-down-character-template) | 3/4 view animated pixel character base template | Free, no redistribution |
| [Animated Character Pack (Szadi art)](https://szadiart.itch.io/animated-character-pack) | Side view animated fantasy pixel characters | Free, no redistribution |
| [Animated Mini Characters 3 (LimeZu)](https://limezu.itch.io/animated-mini-characters-3-platform-free) | Small animated pixel characters for platformers | Free, no redistribution |
| [Animated Stick Figure Character 2D](https://rgsdev.itch.io/animated-stick-figure-character-2d-free-cc0) | Hand drawn animated vector stick figure | CC0 |
| [AW - Lich King](https://artistworld.itch.io/aw-lich-king) | Animated floating lich boss with 4 color palettes | Free, no redistribution |
| [AW - Skeleton Warrior](https://artistworld.itch.io/aw-skeleton-warrior) | Animated side view sword and shield skeleton | Free, no redistribution |
| [Bandits (Sven)](https://sventhole.itch.io/bandits) | Light and heavy animated side view pixel bandit enemies | Free, no redistribution |
| [Birds (Onocentaur)](https://onocentaur.itch.io/birds) | Animated pixel bird sprites for games | Free |
| [Boss Pack LITE: King Slime](https://tinytileset.itch.io/boss-pack-lite-free-64x64-king-slime-boss) | 64x64 4-directional animated slime boss | Check page |
| [Brackeys Platformer Bundle](https://brackeysgames.itch.io/brackeys-platformer-bundle) | 16x16 platformer knight, slime enemies and level tiles | Check page |
| [Calciumtrice RPG Sprites](https://opengameart.org/users/calciumtrice) | Animated 32x32 pixel heroes, monsters and animals | CC BY |
| [Cats Pixel Asset Pack (Pop Shop Packs)](https://pop-shop-packs.itch.io/cats-pixel-asset-pack) | Animated pixel cat sprites in multiple coats | Free, no redistribution |
| [Dino Characters (Arks)](https://arks.itch.io/dino-characters) | 4 animated 24x24 pixel dinosaur characters | CC BY |
| [Dungeon Crawl 32x32 Tiles](https://opengameart.org/content/dungeon-crawl-32x32-tiles) | 32x32 roguelike library of heroes, monsters and items | CC0 |
| [Dungeon Hero (Pixel-Poem)](https://pixel-poem.itch.io/dungeon-hero) | Animated top down 16x16 RPG dungeon hero | Free, no redistribution |
| [Elementals: Leaf Ranger](https://chierit.itch.io/elementals-leaf-ranger) | Animated side view pixel archer with nature bow attacks | CC BY |
| [Elementals: Water Priestess](https://chierit.itch.io/elementals-water-priestess) | Animated side view pixel spellcaster with water skill effects | CC BY |
| [Fantasy Knight (aamatniekss)](https://aamatniekss.itch.io/fantasy-knight-free-pixelart-animated-character) | Side view animated pixel knight with sword attacks | Free, no redistribution |
| [Foozle: Legend Main Character](https://foozlecc.itch.io/legend-main-character) | Animated top down fantasy RPG hero | Check page |
| [Free 3 Cyberpunk Sprites](https://free-game-assets.itch.io/free-3-cyberpunk-sprites-pixel-art) | Animated side view cyberpunk man, woman and cyborg sprites | Free, no redistribution |
| [Free Pixel Art Dragons](https://magicae-games.itch.io/free-pixel-art-dragons) | 4-directional 32x32 animated dragon sprites | Free, no redistribution |
| [Free Space Runner Pack](https://mattwalkden.itch.io/free-space-runner-pack) | Animated sci-fi astronaut and alien character sprites | Check page |
| [Froggo!](https://duckhive.itch.io/froggo) | 16-bit animated pixel frog character | Check page |
| [Glitch Public Domain Game Art](https://archive.org/details/glitch-public-domain-game-art) | Hand drawn 2D characters, animals and creatures from Glitch | CC0 |
| [Gobu-Gobu Goblins](https://chiecola.itch.io/gobu-gobu-goblins) | Animated pixel goblin enemy sprites | Free, no redistribution |
| [GrafxKid Sprite Packs](https://grafxkid.itch.io) | Retro 8-bit and 16-bit platformer characters and enemies | Check page |
| [Hand-Drawn Square Characters (8 Directions)](https://rgsdev.itch.io/hand-drawn-square-characters-animated-8-directions-top-down-free-cc0) | Top down hand drawn characters animated in 8 directions | CC0 |
| [Hero Knight (Sven)](https://sventhole.itch.io/hero-knight) | Side view pixel knight with sword, shield and block animations | Free, no redistribution |
| [Hooded Protagonist (Penzilla)](https://penzilla.itch.io/hooded-protagonist) | Side view animated hooded pixel hero | Check page |
| [Idle Animals (ToffeeCraft)](https://toffeecraft.itch.io/idle-animals-free) | 10 retro pixel animals with idle animations | Free, no redistribution |
| [Kenney Animal Pack Redux](https://kenney.nl/assets/animal-pack-redux) | 30 round cartoon 2D animal sprites and vectors | CC0 |
| [Kenney Modular Characters](https://kenney.nl/assets/modular-characters) | 425 modular 2D vector character limbs, clothes and armor | CC0 |
| [Kenney Monster Builder Pack](https://kenney.nl/assets/monster-builder-pack) | Over 170 modular vector parts to build 2D monsters | CC0 |
| [Kenney Toon Characters 1](https://kenney.nl/assets/toon-characters-1) | 6 vector cartoon characters with 45 poses each | CC0 |
| [LPC Character Bases](https://opengameart.org/content/lpc-character-bases) | Modular top down RPG character bodies and animations | CC BY-SA, credit required |
| [LPC Monsters](https://opengameart.org/content/lpc-monsters) | Top down RPG monster sprites in Liberated Pixel Cup style | CC BY-SA, credit required |
| [LPC Style Farm Animals](https://opengameart.org/content/lpc-style-farm-animals) | Top down cows, pigs, chickens and farm animals | CC BY |
| [Male and Female Sidescroller Characters](https://gandalfhardcore.itch.io/free-pixel-art) | Side view animated male and female pixel characters | Free, no redistribution |
| [Medieval Fantasy Character Pack (OcO)](https://oco.itch.io/medieval-fantasy-character-pack) | Side view animated fantasy hero and enemy sprites | Free, no redistribution |
| [Monster Pack Character (Admurin)](https://admurin.itch.io/free-monster-pack-character) | Animated pixel monster enemy sprites | Free, no redistribution |
| [Mystic Woods](https://game-endeavor.itch.io/mystic-woods) | 16x16 top down hero, slime enemies and forest tiles | Free, non-commercial |
| [Necromancer (CreativeKind)](https://creativekind.itch.io/necromancer-free) | Animated dark fantasy pixel necromancer with spell frames | Free, no redistribution |
| [NightBorne Warrior](https://creativekind.itch.io/nightborne-warrior) | Dark fantasy animated pixel warrior and boss sprite | Free, no redistribution |
| [Ninja Adventure Free Sprites (pzUH)](https://pzuh.itch.io/ninja-adventure-free-sprites) | Side view animated ninja boy and girl sprites | Check page |
| [Pipoya RPG Character Sprites 32x32](https://pipoya.itch.io/pipoya-free-rpg-character-sprites-32x32) | Top down 4-directional RPG heroes and NPCs | Free, no redistribution |
| [Pixel Frog: Pirate Bomb](https://pixelfrog-assets.itch.io/pirate-bomb) | Bomb throwing pirate hero and animated enemy crew | Check page |
| [Pixel Frog: Tiny Swords](https://pixelfrog-assets.itch.io/tiny-swords) | Top down knights, goblins, buildings and terrain | CC0 |
| [Pixel Frog: Treasure Hunters](https://pixelfrog-assets.itch.io/treasure-hunters) | Pirate platformer hero, enemies, traps and terrain | Check page |
| [Pixel Monster RPG Pack (BDragon1727)](https://bdragon1727.itch.io/pixel-monster-rpg-pack) | Retro RPG monster sprites (free version non-commercial) | Free, non-commercial |
| [playerSprites (Analog Studios)](https://analogstudios.itch.io/playersprites) | Small retro animated platformer hero sprite sheets | Check page |
| [Retro Hell Space](https://petricakegames.itch.io/retro-hell-space-sci-fi-tileset) | Animated pixel astronaut, sci-fi enemies and tiles | Free, no redistribution |
| [Rocky Roads](https://essssam.itch.io/rocky-roads) | 16x16 platformer characters, enemies, animals and terrain | CC0 |
| [Rogue Knight (Kronovi)](https://darkpixel-kronovi.itch.io/rogue-knight) | Dark fantasy animated side view pixel knight | Free, no redistribution |
| [Slime Character (NYKNCK)](https://nyknck.itch.io/slime-character) | Animated pixel slime character sprites | CC BY |
| [Sole Female (PixiVan)](https://pixivan.itch.io/sole-female-free-version) | Side view animated pixel heroine with platformer moves | Free, no redistribution |
| [Space Man 2D Game Character](https://marwamj.itch.io/space-man-2d-game-character) | Cartoon 2D animated astronaut sprite | Free, no redistribution |
| [Tiny 16: Basic (Sharm)](https://opengameart.org/content/tiny-16-basic) | 16x16 top down RPG characters, monsters and tiles | CC BY |
| [Tiny Adventure Pack Plus](https://vryell.itch.io/tiny-adventure-pack-plus) | Top down animated pixel protagonist and adventure sprites | Free, no redistribution |
| [Tiny Axolotl (Pop Shop Packs)](https://pop-shop-packs.itch.io/tiny-axolotl) | Animated pixel axolotl sprites in several colors | Free, no redistribution |
| [Tiny Nin](https://churrogelato.itch.io/tiny-nin) | Small animated platformer pixel ninja | CC BY |
| [Tradefolk: 32 Townsfolk NPCs](https://hopefulsham.itch.io/tradefolk) | 32 top down 16x16 townsfolk NPCs with portraits | Check page |
| [Liberated Pixel Cup](https://lpc.opengameart.org) | Large shared set of top down RPG characters, tiles and items in one style | CC BY-SA, credit required |
| [SpriteLib](https://www.widgetworx.com/spritelib/) | Classic set of static and animated 2D sprites | Check page |
| [Kenney Pixel Shmup](https://kenney.nl/assets/pixel-shmup) | 16x16 planes, ships and terrain for a shoot 'em up | CC0 |
| [Kenney Space Shooter Redux](https://kenney.nl/assets/space-shooter-redux) | Top down spaceships, enemies, lasers, meteors and power ups | CC0 |

## 2D tilesets and environments

| Name | What | License |
|---|---|---|
| [0x72 Dungeon Tileset II](https://0x72.itch.io/dungeontileset-ii) | 16x16 dungeon tiles with heroes and monsters | CC0 |
| [Sunny Land](https://ansimuz.itch.io/sunny-land-pixel-game-art) | Bright platformer tiles, player and enemies | CC0 |
| [Warped Caves](https://ansimuz.itch.io/warped-caves) | Sci-fi cave platformer set | CC0 |
| [Oak Woods](https://brullov.itch.io/oak-woods) | Forest platformer tiles, backgrounds and a knight | Free, no redistribution |
| [Pixel Crawler](https://anokolisa.itch.io/free-pixel-art-asset-pack-topdown-tileset-rpg-16x16-sprites) | Top down 16x16 RPG tiles and characters | Check page |
| [Sprout Lands](https://cupnooble.itch.io/sprout-lands-asset-pack) | Cozy farming tiles and characters | Free, non-commercial |
| [Cozy Farm](https://shubibubi.itch.io/cozy-farm) | Farming tiles, crops and buildings | Free, non-commercial |
| [Modern Exteriors](https://limezu.itch.io/modernexteriors) | Large modern city top down set (free sample) | Check page |
| [Szadi art](https://szadiart.itch.io) | Fantasy tilesets and props | Check page |
| [Free Game Assets (GUI, sprites, tiles)](https://free-game-assets.itch.io) | Many free 2D packs | Check page |
| [Ultimate Space Game Mega Pack](https://gamesupply.itch.io/ultimate-space-game-mega-asset-package) | Ships, planets, backgrounds and UI for space games | Check page |
| [Pixel Art Top Down Basic](https://cainos.itch.io/pixel-art-top-down-basic) | Clean top down grass, stone and props | Free, no redistribution |
| [Cute Fantasy RPG](https://kenmi-art.itch.io/cute-fantasy-rpg) | 16x16 top down fantasy world (free version) | Free, non-commercial |
| [Tiny Adventure Pack](https://vryell.itch.io/tiny-adventure-pack) | Tiny platformer tiles, hero and enemies | Free, no redistribution |
| [Mossy Cavern](https://maaot.itch.io/mossy-cavern) | Lush cave platformer tiles and backgrounds | Free, no redistribution |
| [Free Pixel Art Forest](https://edermunizz.itch.io/free-pixel-art-forest) | Layered parallax forest background | Check page |
| [2D Pixel Dungeon](https://pixel-poem.itch.io/dungeon-assetpuck) | Dungeon tiles, props and characters | Free, no redistribution |
| [Dungeon Gathering](https://snowhex.itch.io/dungeon-gathering) | Cozy castle dungeon tiles | Check page |
| [Pixel Fantasy Caves](https://szadiart.itch.io/pixel-fantasy-caves) | Cave tileset with background layers | Check page |
| [Sidescroller Forest 16x16](https://anokolisa.itch.io/sidescroller-pixelart-sprites-asset-pack-forest-16x16) | Side view forest tiles and creatures | Check page |
| [Gothicvania Church](https://ansimuz.itch.io/gothicvania-church-pack) | Gothic church tiles and enemies | Check page |
| [Super Retro World Interior](https://gif-superretroworld.itch.io/interior-pack) | Retro style house interiors | Check page |
| [Foozle](https://foozlecc.itch.io) | Space shooter ships, planets and tiles | Check page |
| [Game Art 2D freebies](https://www.gameart2d.com/freebies.html) | Vector platformer tiles and characters | Check page |
| [Bluecarrot16](https://bluecarrot16.itch.io) | Large LPC style RPG tiles and sprites | Check page |
| [0x72 16x16 Industrial Tileset](https://0x72.itch.io/16x16-industrial-tileset) | 16x16 factory and industrial platformer tiles | CC0 |
| [16 Planet Sprites](https://opengameart.org/content/16-planet-sprites) | 2D planet sprites for space backgrounds by Viktor Hahn | Check page |
| [16x16 Indoor RPG Tileset](https://opengameart.org/content/16x16-indoor-rpg-tileset-the-baseline) | 16x16 house interior walls, floors, tables and furniture by Redshrike | Check page |
| [16x16 Overworld Tiles](https://opengameart.org/content/16x16-overworld-tiles) | 16x16 top down RPG grass, water, trees and village tiles by MrBeast | CC BY |
| [16x16 Puny Dungeon Tileset](https://opengameart.org/content/16x16-puny-dungeon-tileset) | 16x16 top down pixel art dungeon walls, floors and traps by Shade | CC0 |
| [2D Pixel Art Isometric Blocks](https://devilsworkshop.itch.io/isometric-pixel-blocks) | Modular pixel art isometric blocks and terrain cubes | CC0 |
| [32x32 Fantasy Tileset](https://opengameart.org/content/32x32-fantasy-tileset) | 32x32 top down fantasy grass, trees, houses and dungeons by Jerom | CC BY-SA, credit required |
| [A Platformer in the Forest](https://opengameart.org/content/a-platformer-in-the-forest) | Retro forest platformer tileset and background by Buch | CC0 |
| [Bit Bonanza](https://v3x3d.itch.io/bit-bonanza) | 10x10 1-bit RPG overworld and dungeon tileset | CC BY |
| [Bountiful Bits](https://v3x3d.itch.io/bountiful-bits) | 10x10 minimal palette top down RPG tileset | CC0 |
| [Breakdown](https://adamatomic.itch.io/breakdown) | Retro facility and sci-fi platformer tiles | CC0 |
| [Buch (OpenGameArt)](https://opengameart.org/users/buch) | Retro pixel art RPG, dungeon and platformer tilesets | Varies |
| [Buch Dungeon Tileset](https://opengameart.org/content/dungeon-tileset) | Top down pixel art stone dungeon walls, floors and props | CC0 |
| [Castle Tiles for RPGs](https://opengameart.org/content/castle-tiles-for-rpgs) | 32x32 castle walls, banners, stone floors and furniture for top down RPGs | CC BY |
| [Cave Free Top Down Tileset](https://ludicarts.itch.io/cave-free-top-down-tileset) | Hand painted high resolution top down cave tiles and props | CC BY |
| [Cavernas](https://adamatomic.itch.io/cavernas) | Retro 8x8 underground cave platformer tileset | CC0 |
| [City Pack Top Down](https://nyknck.itch.io/citypackpixelart) | Top down pixel art city buildings, roads, cars and bridges | Check page |
| [Cozy Town](https://shubibubi.itch.io/cozy-town) | 16x16 cozy village buildings, paths and interiors (free version) | Free, non-commercial |
| [DawnLike 16x16 Universal Roguelike Tileset](https://opengameart.org/content/dawnlike-16x16-universal-rogue-like-tileset-v181) | 16x16 roguelike tileset using the DawnBringer 16 color palette | CC BY |
| [Dithart Free Sci-Fi Tileset](https://dithart.itch.io/ditharts-free-sci-fi-tileset) | 32x32 top down sci-fi floors, walls and panels with Tiled map | Check page |
| [Forest Lite Pixel Art Tileset](https://sanctumpixel.itch.io/forest-lite-pixel-art-tileset) | 16x16 side view forest tiles with five layer parallax background | Free, no redistribution |
| [Free 16x16 Puny World Tileset](https://merchant-shade.itch.io/16x16-puny-world) | 16x16 top down RPG overworld, cliffs, buildings and animated water | CC0 |
| [Free Ice Forest Platformer Tileset](https://ludicarts.itch.io/free-ice-forest-platformer-tileset) | Hand painted high resolution snowy forest platformer tiles | CC BY |
| [Free Pixel Art Hill](https://edermunizz.itch.io/free-pixel-art-hill) | Layered pixel art hillside and sky parallax background | Check page |
| [Free Platformer Pixel Art Assets](https://wishforge.itch.io/free-platformer-pixel-art-assets) | Side view grass, stone and platformer environment tiles | Free, no redistribution |
| [Glacial Mountains Parallax Background](https://vnitti.itch.io/glacial-mountains-parallax-background) | Layered snowy mountain pixel art background | Free, no redistribution |
| [Grassy Mountains Parallax Background](https://vnitti.itch.io/grassy-mountains-parallax-background) | Layered pixel art green hills, clouds and mountains | Check page |
| [Hand Drawn Isometric Dungeon Assets](https://markgosbell.itch.io/hand-drawn-isometric-dungeon-assets) | Over 50 greyscale hand drawn isometric dungeon map pieces | CC0 |
| [Hex and Tile Terrain Sample Set](https://dgbaumgart.itch.io/hex-and-tile-terrain-sample-set) | Hand painted hexagonal and square map terrain tiles | Free, no redistribution |
| [Hyptosis (OpenGameArt)](https://opengameart.org/users/hyptosis) | Fantasy RPG, town, castle and dungeon tilesets | Varies |
| [Industrial Parallax Background](https://opengameart.org/content/industrial-parallax-background) | Layered factory and pipe silhouette parallax background | CC BY |
| [Isometric Tiles Pixel Art (Devil's Workshop)](https://devilsworkshop.itch.io/isometric-tiles-pixel-art) | Pixel art isometric grass, stone, water and block tiles | CC0 |
| [Japanese City Game Assets (Free)](https://guttykreum.itch.io/free-japanese-city-game-assets) | 32x32 Japanese storefronts, streets, sidewalks and vending machines | Free, no redistribution |
| [Kenney 1-Bit Pack](https://kenney.nl/assets/1-bit-pack) | Over 1000 monochrome tiles across fantasy, modern and sci-fi | CC0 |
| [Kenney Abstract Platformer](https://kenney.nl/assets/abstract-platformer) | Over 370 geometric vector platformer tiles and sprites | CC0 |
| [Kenney Pixel Platformer](https://kenney.nl/assets/pixel-platformer) | Over 200 pixel art platformer tiles, items and sprites | CC0 |
| [Kenney Tiny Dungeon](https://kenney.nl/assets/tiny-dungeon) | 16x16 dungeon crawler tiles, props, items and monsters | CC0 |
| [Kenney Tiny Town](https://kenney.nl/assets/tiny-town) | 16x16 top down village, path, tree and overworld tiles | CC0 |
| [Kevin's Mom's House (analogStudios)](https://kevins-moms-house.itch.io) | Many 16x16 biome tilesets including fantasy, forest, dungeon, desert and tundra | Check page |
| [Liberated Pixel Cup Base Assets](https://opengameart.org/content/liberated-pixel-cup-lpc-base-assets-sprites-map-tiles) | 32x32 RPG terrain, building, interior and prop tiles | CC BY-SA, credit required |
| [Lost Garden Zelda Style Tiles 32x32](https://opengameart.org/content/2d-lost-garden-zelda-style-tiles-resized-to-32x32-with-additions) | 32x32 top down RPG overworld terrain, buildings and mountains | CC BY |
| [Lots of Free 2D Tiles and Sprites](https://opengameart.org/content/lots-of-free-2d-tiles-and-sprites-by-hyptosis) | 32x32 fantasy RPG overworld, castle and dungeon tile sheets by Hyptosis | CC BY |
| [Mage City Arcanos](https://opengameart.org/content/mage-city-arcanos) | 32x32 fantasy town, stone buildings, roofs and props by Hyptosis | CC0 |
| [Mana Seed Gentle Forest](https://seliel-the-shaper.itch.io/gentle-forest) | 16-bit style RPG forest tileset with hills, rocks and animated water | Check page |
| [Medieval Pixel Art Asset Free](https://blackspirestudio.itch.io/medieval-pixel-art-asset-free) | Dungeon tileset and medieval props like doors, ladders and chests | CC BY-SA, credit required |
| [Minifantasy Dungeon](https://krishna-palacio.itch.io/minifantasy-dungeon) | 8x8 top down dungeon tiles, props and sprites (free version) | Free, non-commercial |
| [Modern Interiors](https://limezu.itch.io/moderninteriors) | 16x16 modern house and office interiors (free sample) | Free, non-commercial |
| [Mountain at Dusk Background](https://opengameart.org/content/mountain-at-dusk-background) | Multi layer pixel art dusk mountain and forest silhouette background | CC0 |
| [Orthographic Outdoor Tiles](https://opengameart.org/content/orthographic-outdoor-tiles) | Top down grass, cliff, tree and water RPG tiles by Buch | CC0 |
| [Parallax Space Scene](https://opengameart.org/content/parallax-space-scene-seamlessly-scrolls-too) | Seamlessly scrolling multi layer starfield and space scene | CC0 |
| [Pico 8 Tiles](https://kicked-in-teeth.itch.io/pico-8-tiles) | Over 1000 PICO-8 palette tiles, backgrounds and items | CC BY-SA, credit required |
| [Pixel Art Mountains Tileset and Backgrounds](https://karsiori.itch.io/free-pixel-art-mountains-tileset-and-backgrounds) | 32x32 mountain terrain tiles, props and four layer parallax background | CC0 |
| [Pixel Art Platformer Village Props](https://cainos.itch.io/pixel-art-platformer-village-props) | Medieval village props, crates, signs and lamps for platformers | Free, no redistribution |
| [Pixel Cyberpunk Interior](https://dylestorm.itch.io/pixel-cyberpunk-interior) | 32x32 futuristic room furniture, monitors and control panels | Free, no redistribution |
| [PtDesigns](https://ptdesigns.itch.io) | Isometric pixel art town, street, park and seasonal tiles | CC0 |
| [RPG Nature Tileset Seasons](https://stealthix.itch.io/rpg-nature-tileset) | 32x32 outdoor RPG tiles with standard, snow and autumn variations | CC0 |
| [RPG Tiles Cobble Stone Paths and Town Objects](https://opengameart.org/content/rpg-tiles-cobble-stone-paths-town-objects) | 32x32 RPG cobblestone paths, trees, fences and village props | CC BY-SA, credit required |
| [Screaming Brain Studios](https://screamingbrainstudios.itch.io) | Isometric tiles, hex tiles, space and planet backgrounds | CC0 |
| [Seamless Space Backgrounds](https://screamingbrainstudios.itch.io/seamless-space-backgrounds) | Looping starfield and nebula space backgrounds | CC0 |
| [Space Backgrounds 1](https://opengameart.org/content/space-backgrounds-1) | High resolution nebula and starfield space backgrounds by Rawdanitsu | CC0 |
| [Space Backgrounds 3](https://opengameart.org/content/space-backgrounds-3) | Additional colorful nebula and deep space backdrops by Rawdanitsu | CC0 |
| [Sunnyside World](https://danieldiggle.itch.io/sunnyside) | 16x16 top down farming, village, buildings, interiors and animations | Free, no redistribution |
| [Super Pixel Cave Tileset](https://untiedgames.itch.io/super-pixel-cave-tileset) | 16-bit style underground cave and mine tileset | Check page |
| [Superpowers Asset Packs](https://github.com/sparklinlabs/superpowers-asset-packs) | Collection of 2D tilesets, environments and sprites on GitHub | CC0 |
| [Taiga Asset Pack](https://vnitti.itch.io/taiga-asset-pack) | 16x16 taiga pine forest tiles, stone houses and mountain backgrounds | Check page |
| [Time Fantasy Ashlands Tileset](https://finalbossblues.itch.io/ashlands-tileset) | 16-bit style volcanic and ash RPG terrain tiles | Free, no redistribution |
| [Time Fantasy Atlantis Tileset](https://finalbossblues.itch.io/atlantis-tileset) | 16-bit style underwater ruins and reef RPG tiles | Free, no redistribution |
| [Tiny Wonder Forest](https://butterymilk.itch.io/tiny-wonder-forest) | 16x16 top down forest tiles, houses and seasonal variations (free version) | Check page |
| [Top-Down Adventure Pack](https://o-lobster.itch.io/adventure-pack) | 16x16 top down adventure tiles, traps, hero and enemies | CC BY |
| [Urizen 1Bit Tileset](https://vurmux.itch.io/urizen-onebit-tileset) | Over 5500 monochrome 12x12 tiles for fantasy, modern and sci-fi | CC0 |
| [Warped City](https://ansimuz.itch.io/warped-city) | Cyberpunk city tiles, parallax backgrounds and sprites | CC0 |
| [Zelda-like Tilesets and Sprites](https://opengameart.org/content/zelda-like-tilesets-and-sprites) | 16x16 top down overworld, dungeon, indoor and cave tiles with sprites | CC0 |
| [Kenney Roguelike RPG Pack](https://kenney.nl/assets/roguelike-rpg-pack) | 16x16 top down terrain, buildings, furniture and items | CC0 |
| [Kenney Tower Defense Top Down](https://kenney.nl/assets/tower-defense-top-down) | Top down terrain, towers and units for tower defense | CC0 |

## Effects and particles

| Name | What | License |
|---|---|---|
| [Pixel Art Effect Pack](https://codemanu.itch.io/pixelart-effect-pack) | Explosions, hits, magic and smoke | CC BY |
| [Kenney Particle Pack](https://kenney.nl/assets/particle-pack) | Particle textures for engines | CC0 |
| [Pimen](https://pimen.itch.io) | Animated pixel spell and skill effects | Check page |
| [BDragon1727](https://bdragon1727.itch.io) | Pixel effects, icons and UI | Check page |
| [2D Pixel-Art Spell/Magic FX](https://ppeldo.itch.io/2d-pixel-art-game-spellmagic-fx) | Animated pixel magic and spell spritesheets with Aseprite files | Check page |
| [32x32 Explosion](https://opengameart.org/content/32x32-explosion) | 32x32 pixel explosion spritesheet | CC0 |
| [Ansimuz Explosion Animations Pack](https://ansimuz.itch.io/explosion-animations-pack) | Animated pixel explosion sprite sheets | CC0 |
| [Explosion (Cuzco)](https://opengameart.org/content/explosion) | Pre-rendered explosion animation frames | CC0 |
| [Explosion Effects and More](https://opengameart.org/content/explosion-effects-and-more) | Animated explosions and impact sprite sheets | CC0 |
| [Explosion Set 1 (M484 Games)](https://opengameart.org/content/explosion-set-1-m484-games) | Retro arcade explosion sprite sheets | CC0 |
| [Fireball Spell](https://opengameart.org/content/fireball-spell) | Animated fireball projectile and impact sprites | CC BY |
| [Five Free Pixel Explosions](https://untiedgames.itch.io/five-free-pixel-explosions) | Five animated pixel explosion sprite sheets by unTied Games | Check page |
| [Foozle Pixel Magic Effects](https://foozlecc.itch.io/pixel-magic-effects) | Animated pixel fireballs, portals, wind and elemental spells | CC0 |
| [Free Pixel FX for Jams](https://skulitom.itch.io/free-pixel-fx-and-sounds-for-jams) | Pixel fire, smoke and elemental sprite sheets | CC0 |
| [Frostwindz Fire Explosions](https://frostwindz.itch.io/pixel-art-vfx-fire-explosions-free-version) | Animated pixel fire blasts and explosion sprites | Free, no redistribution |
| [Frostwindz Smoke and Dust](https://frostwindz.itch.io/pixel-art-vfx-smoke-dust-free-version) | Animated pixel smoke clouds and dust puffs | Free, no redistribution |
| [Godot Particle and VFX Textures](https://github.com/RPicster/Godot-particle-and-vfx-textures) | Glow, flare, spark and smoke textures for particle systems | CC0 |
| [Kenney Smoke Particles](https://kenney.nl/assets/smoke-particles) | Cartoon smoke, puff and explosion particle sprites | CC0 |
| [Kenney Splat Pack](https://kenney.nl/assets/splat-pack) | Paint, mud and liquid splash sprites | CC0 |
| [Lightning Shock Spell](https://opengameart.org/content/lightning-shock-spell) | Animated lightning bolt and shock effect frames | CC BY |
| [Magic Missiles](https://opengameart.org/content/magic-missiles) | Animated magic projectile sprites | CC BY |
| [NYKNCK](https://nyknck.itch.io) | Animated pixel hit, fire, wind and magic effect sprites | Check page |
| [PVFX Foundry](https://nerijs.itch.io/pvfx-foundry) | Pixel explosions, slashes, spells and hit effects with JSON data | CC0 |
| [Smoke Aura](https://opengameart.org/content/smoke-aura) | Animated smoke ring and aura spritesheet | CC0 |
| [Spellspark Free](https://khurdbeen.itch.io/spellspark-free) | 12 pixel combat effects including slashes, hits, lightning and fireballs | CC0 |
| [Stealthix Animated Effects](https://stealthix.itch.io/animated-effects) | Pixel art hit, smoke and action effect sprites | Free, no redistribution |
| [Stealthix Animated Fires](https://stealthix.itch.io/animated-fires) | Looping pixel art fire and flame animations | CC0 |
| [Super Pixel Effects Mini Pack 1](https://untiedgames.itch.io/super-pixel-effects-mini-pack-1) | Animated pixel explosions, smoke and impact effects | Check page |
| [XYEzawr](https://xyezawr.itch.io) | Over 20 free pixel effect packs for fire, explosions, blood and magic | Free, no redistribution |
| [pixelfx.io](https://pixelfx.io/) | Animated pixel art effects with recoloring and sprite sheet export | Free |

## Icons and UI

| Name | What | License |
|---|---|---|
| [game-icons.net](https://game-icons.net) | Over 4000 vector game icons, recolor online | CC BY |
| [Kenney UI Pack](https://kenney.nl/assets/ui-pack) | Buttons, panels, sliders and more | CC0 |
| [Lospec palettes](https://lospec.com/palette-list) | Pixel art color palettes to keep a consistent look | Free |
| [Complete UI Essential Pack](https://crusenho.itch.io/complete-ui-essential-pack) | Pixel buttons, bars, panels and icons | CC BY |
| [0x72 DungeonUI](https://0x72.itch.io/dungeonui) | 16x16 pixel dungeon frames, bars and menu panels | CC0 |
| [100 Glitch Icons](https://opengameart.org/content/100-glitch-icons) | 100 painted fantasy icons and inventory items | CC0 |
| [13 Unique Cursors](https://opengameart.org/content/13-unique-cursors) | Fantasy and stylized game mouse pointers | CC0 |
| [16x16 RPG Item Pack](https://alexs-assets.itch.io/16x16-rpg-item-pack) | 16x16 pixel weapons, potions and inventory items | CC0 |
| [496 Pixel Art RPG Icons](https://opengameart.org/content/496-pixel-art-icons-for-medievalfantasy-rpg) | 496 medieval fantasy weapons, armor, food and loot icons | CC0 |
| [700+ RPG Icons](https://opengameart.org/content/700-rpg-icons) | Fantasy RPG item, gear and skill icons | CC BY |
| [Admurin's Freebies Mega Pack](https://admurin.itch.io/mega-admurins-freebies) | Pixel RPG items, weapons, potions, food and UI icons | Free, no redistribution |
| [Controller & Keyboard Icons](https://vryell.itch.io/controller-keyboard-icons) | Pixel input prompts for PC, Xbox, PlayStation and Switch | Free, no redistribution |
| [Controllercons](https://github.com/controllercons/controllercons.github.io) | SVG and webfont icons for retro and modern controllers | Free |
| [Fantasy Icon Pack (Ravenmore)](https://opengameart.org/content/fantasy-icon-pack-by-ravenmore-0) | Painted fantasy item icons for inventories and shops | CC BY |
| [Fantasy Wooden GUI](https://kanekizlf.itch.io/fantasy-wooden-gui-free) | Hand-drawn wooden RPG panels, buttons and windows | Check page |
| [Franuka RPG Icon Pack Demo](https://franuka.itch.io/rpg-icon-pack-demo) | 16x16 pixel weapons, potions, food and loot icons | Free, no redistribution |
| [Franuka RPG UI Pack Demo](https://franuka.itch.io/rpg-ui-pack-demo) | Pixel RPG menu frames, buttons and HUD elements | Free, no redistribution |
| [Free Pixel Food (Henry Software)](https://henrysoftware.itch.io/pixel-food) | 64 pixel art 16x16 food and drink icons | CC0 |
| [Free UI Asset Pack 1](https://opengameart.org/content/free-ui-asset-pack-1) | Clean panels, buttons and icons for game menus | CC0 |
| [Godot Controller Icons](https://github.com/rsubtil/controller_icons) | Keyboard and gamepad prompt sprites for Xbox, PlayStation and Switch | CC0 |
| [Golden UI](https://opengameart.org/content/golden-ui-bigger-than-ever-edition) | Gold-trimmed medieval RPG frames, windows and buttons | CC BY-SA, credit required |
| [Karsiori](https://karsiori.itch.io) | Pixel buttons, keys, food and prop icons | Check page |
| [Kenney Board Game Icons](https://kenney.nl/assets/board-game-icons) | Dice, cards, tokens and tabletop UI icons | CC0 |
| [Kenney Cursor Pack](https://kenney.nl/assets/cursor-pack) | Vector mouse pointers, hands and crosshair cursors | CC0 |
| [Kenney Fantasy UI Borders](https://kenney.nl/assets/fantasy-ui-borders) | Decorative frames and nine-slice borders for fantasy menus | CC0 |
| [Kenney Game Icons](https://kenney.nl/assets/game-icons) | Vector icons for menus, settings and HUDs | CC0 |
| [Kenney Input Prompts](https://kenney.nl/assets/input-prompts) | Keyboard, mouse and console controller button icons | CC0 |
| [Kenney UI Pack: Pixel Adventure](https://kenney.nl/assets/ui-pack-pixel-adventure) | Pixel art buttons, panels and bars for adventure games | CC0 |
| [Kenney UI Pack: Sci-Fi](https://kenney.nl/assets/ui-pack-sci-fi) | Clean sci-fi panels, bars and buttons | CC0 |
| [Keyboard Keys for UI](https://dreammix.itch.io/keyboard-keys-for-ui) | Pixel art keyboard key sprites with pressed states | Check page |
| [Kyrise's Free 16x16 RPG Icon Pack](https://kyrise.itch.io/kyrises-free-16x16-rpg-icon-pack) | 16x16 pixel RPG items, weapons, armor and consumables | CC BY |
| [Painterly Spell Icons](https://opengameart.org/content/painterly-spell-icons-part-1) | Hand-painted fantasy spell and ability icons | CC BY-SA, credit required |
| [Pixel Mart](https://ghostpixxells.itch.io/pixel-mart) | 32x32 pixel grocery, snack and shop item icons | CC0 |
| [Pixel Potions Pack (Free Samples)](https://pixelcampgames.itch.io/pixel-potions-pack-free-samples) | Pixel art potion bottles and flasks | Free, no redistribution |
| [Pocket Inventory Player UI](https://humblepixel.itch.io/pocket-inventory-series-5-player-status) | Pixel HUD status bars, hearts and inventory UI | Free, no redistribution |
| [Prinbles](https://prinbles.itch.io) | Flat and cartoon GUI kits and button packs | Check page |
| [Roguelike/RPG Items](https://opengameart.org/content/roguelikerpg-items) | Pixel art weapons, potions, scrolls and dungeon loot | CC BY-SA, credit required |
| [RPG Game UI](https://opengameart.org/content/rpg-game-ui) | Fantasy HUD panels, bars and inventory frames | CC0 |
| [RPG GUI Construction Kit](https://opengameart.org/content/rpg-gui-construction-kit-v10) | Stone and wood RPG panels, frames, bars and buttons | CC BY |
| [Shikashi's Fantasy Icons Pack](https://shikashipx.itch.io/shikashis-fantasy-icons-pack) | 32x32 pixel weapons, potions, food and RPG item icons | CC BY |
| [Simple Pixel Cursors](https://gabl18.itch.io/simple-pixel-cursors) | Light and dark pixel mouse pointers in CUR and ANI formats | CC0 |
| [Sprout Lands UI Pack](https://cupnooble.itch.io/sprout-lands-ui-pack) | Cozy pixel menu frames, buttons, sliders and icons | Free, non-commercial |
| [ToffeeCraft](https://toffeecraft.itch.io) | Cozy, retro and fantasy pixel UI kits and buttons | Check page |
| [Wenrexa](https://wenrexa.itch.io) | Sci-fi, minimal and casual game UI kits and icons | Check page |
| [2D Cartoon Mobile Game UI Pack](https://graphicburger.com/mobile-game-gui/) | Layered PSD of cartoon buttons, panels and icons | Check page |
| [420 Pixel Art Icons for RPGs](https://7soul1.deviantart.com/art/420-Pixel-Art-Icons-for-RPG-129892453) | Item, weapon and skill icons for RPGs | Check page |
| [Controller and Keyboard Prompts](https://thoseawesomeguys.com/prompts/) | Button prompts for Xbox, PlayStation, Switch, Steam Deck and keyboard | CC0 |
| [Google Material Icons](https://fonts.google.com/icons) | Thousands of clean interface icons as SVG, PNG and font | Free |
| [Iconify](https://icon-sets.iconify.design/) | Search across 200,000+ open source icons | Varies |
| [Iconito Game Food Icons](https://iconi.to/game-food-icons) | Food icons for cooking, farming and cozy games | Free |
| [Iconmonstr](https://iconmonstr.com/) | Simple black interface icons | Check page |
| [Kenney Playing Cards Pack](https://kenney.nl/assets/playing-cards-pack) | Full card deck with backs, chips and dice | CC0 |
| [World Pixel UI free samples](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker) | Pixel UI samples for Godot 4 and RPG Maker plus 100 icons, AI assisted (script-drawn); free for commercial games | Free, no redistribution |

## 3D models

| Name | What | License |
|---|---|---|
| [Quaternius](https://quaternius.com) | Rigged and animated low poly characters and props | CC0 |
| [Kay Lousberg (KayKit)](https://kaylousberg.itch.io) | Stylized 3D characters, dungeons and props | Varies |
| [Poly Haven models](https://polyhaven.com/models) | Photoreal scanned props | CC0 |
| [Poly Pizza](https://poly.pizza) | Low poly model search | CC0 or CC BY, per model |
| [Sketchfab free models](https://sketchfab.com/features/free-3d-models) | Huge searchable 3D model library | Varies |
| [Mixamo](https://www.mixamo.com) | Free rigging and motion capture animations for 3D characters | Check page |
| [ACCAD Open Motion Project](https://accad.osu.edu/research/motion-lab/mocap-system-and-data) | Human motion capture clips from Ohio State University | CC BY |
| [Ace Spectre](https://ace-spectre.itch.io) | PS1-style low poly weapons, trains and rural house prefabs | Check page |
| [AlmsyONE](https://almsyone.itch.io) | Low poly dungeon, medieval village, western and sci-fi kits | Check page |
| [Amano007](https://amano007.itch.io) | Free low poly and PSX samplers for interiors, taverns and roadside stops | Check page |
| [AssetHunts](https://assethunts.itch.io) | Free modular 3D prototyping kits and stylized game props | Check page |
| [Avramania](https://avramania.itch.io) | Low poly medieval, dungeon, ruins, food and market prop packs | CC0 |
| [Bandai Namco Research Motion Dataset](https://github.com/BandaiNamcoResearchInc/Bandai-Namco-Research-Motiondataset) | Stylized and everyday human motion capture clips in BVH format | Free, non-commercial |
| [BigFe](https://bigfe.itch.io) | Free PSX prop samplers for horror and winter cabin scenes | Check page |
| [Bitkiln](https://bitkiln.itch.io) | Free PSX starter samplers for horror monsters, rooms and FPS arms | Check page |
| [Blend Swap](https://blendswap.com) | Community library of Blender 3D models and rigs, free account | Varies |
| [Blender Demo Files](https://www.blender.org/download/demo-files/) | Official Blender demo scenes and CC0 human base meshes | Varies |
| [Blendkit](https://www.blendkit.com) | Searchable Blender 3D model library with a free tier | Varies |
| [Broken Vector: Free Low Poly Pack](https://brokenvector.itch.io/free-low-poly-pack) | Low poly trees, rocks, vehicles and environment props | Free, no redistribution |
| [Broken Vector: Ultimate Low Poly Dungeon](https://brokenvector.itch.io/ultimate-low-poly-dungeon) | Stylized modular dungeon tiles, walls and props | CC BY |
| [CC0Tree](https://github.com/SkywolfGameStudios/CC0Tree) | Low poly 3D props, structures and nature models in FBX format | CC0 |
| [Cenji](https://cenji.itch.io) | Low poly modular dungeon, interior and vehicle packs | Check page |
| [Cinevva Animations](https://cinevva.itch.io) | Browser library of humanoid animations and static poses | Check page |
| [Deezbunz](https://deezbunz.itch.io) | Low poly PS1-style horror clutter, furniture and graveyard props | Check page |
| [Dev Assets](https://devassets.com) | Game-ready 3D packs including weapons, terrain and environments | Free, no redistribution |
| [Elbolilloduro](https://elbolilloduro.itch.io) | PSX-style low poly buildings, interiors, roads, props and characters | Check page |
| [Fab](https://www.fab.com) | Marketplace with free 3D models, characters and environments | Varies |
| [Fertile Soil Productions](https://fertile-soil-productions.itch.io) | Modular low poly villages, temples, terrain and spaceship blocks | Check page |
| [Gobkit](https://gobkit.itch.io) | Rigged and animated low poly characters, animals and dinosaurs | CC0 |
| [Gravy Assets](https://gravyassets.itch.io) | Low poly nature kits, PSX trees, grass and horror props | Free, no redistribution |
| [Jinvira](https://jinvira.itch.io) | Free low poly rock, tree and Unreal character animation samples | Check page |
| [Kenney 3D assets](https://kenney.nl/assets/category:3D) | Modular low poly kits for cities, nature, cars, space and dungeons | Check page |
| [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) | Reference glTF and GLB 3D models with PBR materials | Varies |
| [KinemIQ Studio](https://kinemiq.app) | Browser library of game-ready humanoid animations in FBX, GLB and BVH | Varies |
| [LIFTLINE Frames: Pack 01](https://gallaex253.itch.io/liftline-frames-pack-01) | 4 rigged and textured mech characters in GLB and FBX | CC BY |
| [Low Poly People](https://davidjalbert.itch.io/low-poly-people) | 18 rigged low poly humanoid characters by David Jalbert | CC BY |
| [Lowbit Lab](https://lowbitlab.itch.io) | Free PSX horror NPC, house and environment samplers | Free, no redistribution |
| [Monogon](https://monogon.itch.io) | Voxel towns, dungeons, robots, spaceships and vehicles by Max Parata | Check page |
| [NaiveGoblin](https://naivegoblin.itch.io) | Low poly winter, western town and modular environment kits | Check page |
| [NASA 3D Resources](https://science.nasa.gov/3d-resources/) | Official 3D models of spacecraft, rovers, satellites and planets | Check page |
| [Orvakoz](https://orvakoz.itch.io) | Low poly modular fishing village and nature environment kits | CC0 |
| [Polyfork Catalog](https://github.com/lucas-martinic/polyfork-catalog) | Low poly GLB 3D model catalog for web and game engines | CC BY |
| [Polygonal Mind CC0 3D Models](https://github.com/ToxSam/cc0-models-Polygonal-Mind) | Over 900 low poly GLB buildings, props and environment pieces | CC0 |
| [PSX Style Cars](https://ggbot.itch.io/psx-style-cars) | Retro low poly cars with textures and sound effects by GGBotNet | CC0 |
| [Retro 3D Graphics Collection](https://github.com/Miziziziz/Retro3DGraphicsCollection) | Community collection of PS1-style retro 3D models | Check page |
| [SciFi Vehicles Demo Pack](https://vaelntn.itch.io/scifi-vehicles-demo-pack) | 10 stylized sci-fi vehicles in GLB, FBX and OBJ formats | Free, no redistribution |
| [SFU Motion Capture Database](https://mocap.cs.sfu.ca) | Academic human and martial arts motion capture data | Free, non-commercial |
| [Smithsonian 3D Digitization](https://3d.si.edu) | Photogrammetry 3D scans of museum artifacts, fossils and specimens | Check page |
| [Stark Crafts](https://starkcrafts.itch.io) | PS1-style dark fantasy horror, forest and dungeon 3D packs | Check page |
| [The Base Mesh](https://www.thebasemesh.com) | Clean base meshes of people, animals, props and vehicles | CC0 |
| [The Fool's Foundry](https://the-fools-foundry.itch.io) | Modular low poly medieval tavern and village kits | CC0 |
| [Tiny Treats](https://tinytreats.itch.io) | Stylized low poly interiors, furniture, cafes and food props | Check page |
| [Vuena](https://vuena.itch.io) | Free low poly and PBR samplers for animals, interiors and props | Check page |
| [WillowBoxArt](https://willowboxart.itch.io) | Stylized toon modular props, kitchen and seasonal 3D samples | Check page |
| [Zsky](https://zsky2000.itch.io) | Low poly medieval villages, RPG props, animals, food and weapons | CC BY |
| [Blender 3D models](https://www.blender-models.com/) | Community Blender models and effects | Varies |
| [Free Character Animations (rancidmilk)](https://rancidmilk.itch.io/free-character-animations) | 2,000+ humanoid motion capture animations | Check page |
| [SceneCrate](https://scenecrate.com/free-3d-game-assets) | Walkable 3D scenes with buildings, terrain and props as GLB | CC0 |
| [Kenney Castle Kit](https://kenney.nl/assets/castle-kit) | Modular low poly castle walls, towers and siege weapons | CC0 |
| [Kenney Food Kit](https://kenney.nl/assets/food-kit) | Low poly food, drinks and kitchen items | CC0 |
| [Kenney Furniture Kit](https://kenney.nl/assets/furniture-kit) | Low poly furniture for every room of a house | CC0 |
| [Kenney Nature Kit](https://kenney.nl/assets/nature-kit) | Low poly trees, rocks, plants, cliffs and paths | CC0 |
| [Kenney Pirate Kit](https://kenney.nl/assets/pirate-kit) | Low poly ships, islands, cannons and treasure | CC0 |
| [Kenney Platformer Kit](https://kenney.nl/assets/platformer-kit) | Low poly platforms, hazards, coins and characters | CC0 |
| [Kenney Racing Kit](https://kenney.nl/assets/racing-kit) | Low poly race track pieces, cars and scenery | CC0 |
| [Kenney Space Kit](https://kenney.nl/assets/space-kit) | Low poly space base parts, rockets and astronauts | CC0 |

## Textures and HDRIs

| Name | What | License |
|---|---|---|
| [Poly Haven](https://polyhaven.com) | HDRIs, PBR textures and models | CC0 |
| [ambientCG](https://ambientcg.com) | PBR materials, HDRIs and decals | CC0 |
| [Tiny Texture Pack](https://screamingbrainstudios.itch.io/tiny-texture-pack) | Small seamless retro textures | CC0 |
| [cgbookcase](https://www.cgbookcase.com) | PBR textures | CC0 |
| [3DTextures.me](https://3dtextures.me) | Seamless PBR materials | CC0 |
| [3DAssets.one](https://3dassets.one) | Search engine indexing free PBR textures, HDRIs and models across sites | Varies |
| [Crunch PSX Free](https://khurdbeen.itch.io/crunch-psx-free) | 10 tileable 64px and 128px PS1-style textures | CC0 |
| [FreePBR](https://freepbr.com) | Seamless PBR texture sets for game engines | Check page |
| [FreeStylized](https://freestylized.com) | Hand-painted stylized PBR materials, textures and skyboxes | Check page |
| [HDRI-Skies](https://hdri-skies.com/free-hdri/) | Panoramic 360 HDRI sky maps, free section | Free, no redistribution |
| [HDRMaps Freebies](https://hdrmaps.com/freebies/) | High-resolution EXR HDRI skies and environment maps | Check page |
| [Kenney Prototype Textures](https://kenney.nl/assets/prototype-textures) | Over 75 grid textures for 3D level greyboxing and blockouts | CC0 |
| [LazyTextures](https://lazytextures.com) | Seamless PBR materials and environment textures | CC0 |
| [Little Martian](https://little-martian.itch.io) | Retro low-resolution texture packs for PS1-style 3D projects | Check page |
| [LotPixel](https://www.lotpixel.com) | Scanned PBR materials and decals with a free tier | Free, no redistribution |
| [NASA SVS Deep Star Maps](https://svs.gsfc.nasa.gov/4851/) | High-resolution EXR 360 starfield and Milky Way skyboxes | Check page |
| [Nidorx MatCaps](https://github.com/nidorx/matcaps) | Library of PNG MatCap shading spheres for 3D materials | Varies |
| [NoEmotion HDRs](https://noemotionhdrs.net) | 150 spherical 15K HDRI sky and daylight maps | Check page |
| [OpenFootage](https://www.openfootage.net) | 360 HDRIs and textures for non-commercial projects | Free, non-commercial |
| [PhilipK Texture Sets](https://www.philipk.net/) | Modular sci-fi, industrial and ancient seamless texture packs | CC BY |
| [Planet Surface Skyboxes](https://screamingbrainstudios.itch.io/planet-surface-skyboxes) | 64 alien and planetary surface skyboxes in cubemap and panorama formats | CC0 |
| [ShareTextures](https://www.sharetextures.com) | Seamless PBR materials up to 4K and 3D models | Free, no redistribution |
| [Solar System Scope Textures](https://www.solarsystemscope.com/textures/) | Equirectangular planet, moon and Milky Way skybox textures | CC BY |
| [StylizedTextures](https://stylizedtextures.com) | Seamless stylized PBR material sets up to 4K | Check page |
| [Texture Ninja](https://texture.ninja) | Photo-based public domain surface textures by Joost Vanhoutte | Check page |
| [TextureBox](https://texturebox.com) | Seamless PBR materials, free account and credit required | Check page |
| [TextureCan](https://www.texturecan.com) | Seamless 4K PBR materials and procedural textures | Check page |
| [Textures.com](https://www.textures.com) | Large PBR and photo texture library with free daily credits | Check page |
| [Yughues (Nobiax) on OpenGameArt](https://opengameart.org/users/yughues) | Large archive of seamless PBR surface textures and 3D foliage | Check page |
| [3DTexel](https://3dtexel.com/free-library/) | Handmade PBR materials, HDRIs, decals and models | CC0 |
| [CC0 Materials](https://cc0materials.com) | PBR textures up to 4K with OpenGL and DirectX normal maps | CC0 |
| [TextureKing](https://www.textureking.com/) | Free stock textures of stone, wood, metal and more | Check page |
| [Textures for Free](https://texturesforfree.com/) | 4,500+ high resolution photo textures | Check page |

## Sound effects

| Name | What | License |
|---|---|---|
| [Kenney audio](https://kenney.nl/assets/category:Audio) | UI clicks, impacts, voices and retro sounds | CC0 |
| [Awesome Free Game Sounds](https://github.com/loocnguyn/awesome-free-game-sounds) | 120 sounds for menus, combat, magic, footsteps and retro games | CC0 |
| [512 Sound Effects (8-bit)](https://opengameart.org/content/512-sound-effects-8-bit-style) | Large retro sound pack by Juhani Junkala | CC0 |
| [Kronbits Free SFX](https://kronbits.itch.io/freesfx) | Retro game sounds | CC0 |
| [RPG Essentials SFX](https://leohpaz.itch.io/rpg-essentials-sfx-free) | Spells, hits, items and UI for RPGs | Free, no redistribution |
| [Sonniss GDC bundles](https://sonniss.com/gameaudiogdc) | Many gigabytes of pro sound effects released each year | Free, no redistribution |
| [Freesound](https://freesound.org) | Huge community sound library | Varies |
| [Mixkit game sounds](https://mixkit.co/free-sound-effects/game/) | Clean game sound effects | Free, no redistribution |
| [Pixabay sound effects](https://pixabay.com/sound-effects/) | Large sound library | Free, no redistribution |
| [Universal UI Soundpack](https://ellr.itch.io/universal-ui-soundpack) | Menu and interface sounds | CC BY |
| [Retro Sounds](https://dagurasusk.itch.io/retrosounds) | Retro game sound effects | CC BY |
| [FilmCow SFX](https://filmcow.itch.io/filmcow-sfx) | Big general sound effects library | Check page |
| [Shapeforms Free SFX](https://shapeforms.itch.io/shapeforms-audio-free-sfx) | Sci-fi, UI and impact sounds | Check page |
| [8-bit and 16-bit SFX](https://jdwasabi.itch.io/8-bit-16-bit-sound-effects-pack) | Short retro sound pack | Check page |
| [Zapsplat](https://www.zapsplat.com) | Large sound library, free account | Check page |
| [10 8-Bit Coin Sounds](https://opengameart.org/content/10-8bit-coin-sounds) | Retro 8-bit coin and collectible chimes by Luke.RUSTLTD | CC0 |
| [100 CC0 Metal and Wood SFX](https://opengameart.org/content/100-cc0-metal-and-wood-sfx) | 100 metallic and wooden hits, clangs and foley by rubberduck | CC0 |
| [100 CC0 SFX](https://opengameart.org/content/100-cc0-sfx) | 100 general game sound effects by rubberduck | CC0 |
| [100 CC0 SFX #2](https://opengameart.org/content/100-cc0-sfx-2) | Second collection of 100 general game sounds by rubberduck | CC0 |
| [100+ Game Sound Effects](https://opengameart.org/content/100-plus-game-sound-effects-wavoggm4a) | General arcade, action and platformer sounds by Damaged Panda | CC BY |
| [11 Male Human Pain and Death Sounds](https://opengameart.org/content/11-male-human-paindeath-sounds) | Male character hurt, grunt and death vocalizations | CC BY |
| [20 Sword Sound Effects (Attacks and Clashes)](https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes) | Sword swings, blade clashes and metallic hits by StarNinjas | Check page |
| [35 Wooden Cracks, Hits and Destructions](https://opengameart.org/content/35-wooden-crackshitsdestructions) | Wood impacts, splinters and breaking foley by independent.nu | CC0 |
| [50 CC0 Retro Synth SFX](https://opengameart.org/content/50-cc0-retro-synth-sfx) | 50 retro synth and arcade sound effects by rubberduck | CC0 |
| [50 CC0 Sci-Fi SFX](https://opengameart.org/content/50-cc0-sci-fi-sfx) | 50 sci-fi lasers, engines and futuristic sounds by rubberduck | CC0 |
| [75 CC0 Breaking, Falling and Hit SFX](https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx) | 75 impacts, crashes, falls and breakage sounds by rubberduck | CC0 |
| [8 Magic Attacks](https://opengameart.org/content/8-magic-attacks) | Fantasy magic attack sound effects by Leohpaz | CC BY |
| [8-bit Sound Effect Pack](https://opengameart.org/content/8-bit-sound-effect-pack) | Retro 8-bit jumps, coins, hits and arcade sounds | Check page |
| [8-Bit Sound Effects Library](https://opengameart.org/content/8-bit-sound-effects-library) | Retro 8-bit jumps, hits, menus and pickups by Little Robot Sound Factory | CC BY |
| [80 CC0 Creature SFX](https://opengameart.org/content/80-cc0-creature-sfx) | 80 creature vocalizations, growls and monster noises by rubberduck | CC0 |
| [8bit-sfx](https://github.com/cportka/8bit-sfx) | Open-source synthesized 8-bit chiptune sound effects library | Free |
| [99Sounds](https://99sounds.org/) | Curated sci-fi, cinematic, foley and ambient sound design packs | Free, no redistribution |
| [Adobe Audition Sound Effects](https://www.adobe.com/products/audition/offers/AdobeAuditionDLCSFX.html) | Thousands of uncompressed WAV foley, footsteps, ambience and UI sounds | Free, no redistribution |
| [BBC Sound Effects](https://sound-effects.bbcrewind.co.uk/) | Over 33,000 archive field recordings and everyday sound effects | Free, non-commercial |
| [BigSoundBank](https://bigsoundbank.com/) | Foley, nature, animals, vehicles and everyday sound recordings | Check page |
| [blip8 sounds](https://sindriax.itch.io/blip8-sounds) | 181 synthesized 8-bit chiptune sound effects | CC0 |
| [Cici Fyre Bright Female Voice Clips](https://cicifyre.itch.io/free-voice-clips-pack-bright-female) | Bright female character voice reactions, laughs and greetings | CC0 |
| [Cici Fyre RPG Voice Starter Pack](https://cicifyre.itch.io/rpg-voice-starter-pack) | RPG combat grunts, magic chants and vocal cues | CC0 |
| [ColorAlpha 50 Menu Interface SFX](https://coloralpha.itch.io/50-menu-interface-sfx) | 50 UI button, hover, confirm and menu navigation sounds | CC BY |
| [Door Open, Door Close Set](https://opengameart.org/content/door-open-door-close-set) | Recorded door opening and closing foley by qubodup | CC0 |
| [Fantasy Sound Effects Library](https://opengameart.org/content/fantasy-sound-effects-library) | Fantasy spells, creatures, traps and RPG sounds by Little Robot Sound Factory | CC BY |
| [Fantozzi's Footsteps (Grass, Sand, Stone)](https://opengameart.org/content/fantozzis-footsteps-grasssand-stone) | Outdoor footstep recordings on grass, sand and stone | CC0 |
| [Footsteps on Different Surfaces](https://opengameart.org/content/footsteps-on-different-surfaces) | Walking and running footsteps across wood, gravel, stone and dirt | CC BY |
| [Free To Use Sounds](https://www.freetousesounds.com/) | Field recordings, cityscapes and nature ambiences (selected free packs) | Check page |
| [GameSounds.xyz](https://gamesounds.xyz/) | Searchable browser for Sonniss GDC and other royalty-free game sound packs | Varies |
| [Ghosthack Free Sample Packs](https://www.ghosthack.de/free_sample_packs/) | Free cinematic impacts, risers, foley and sci-fi sound packs | Free, no redistribution |
| [Horror Sound Effects Library](https://opengameart.org/content/horror-sound-effects-library) | Eerie stingers, drones and horror foley by Little Robot Sound Factory | CC BY |
| [Hove Audio Free Sci-Fi UI SFX Pack](https://hoveaudio.itch.io/free-sci-fi-ui-sound-effects-pack) | Futuristic sci-fi HUD beeps, alerts and interface clicks | Check page |
| [Hove Audio Lightning Magic SFX (Free)](https://hoveaudio.itch.io/lightning-magic-sound-effects-pack-free-version) | Electric spell casts, thunder cracks and magic zaps | Check page |
| [Hove Audio Sword Combat SFX (Free)](https://hoveaudio.itch.io/sword-combat-sound-effects-pack-free-version) | Sword swings, blade clashes and melee hit sound effects | Check page |
| [Interface Sounds Starter Pack](https://opengameart.org/content/interface-sounds-starter-pack) | Menu clicks, switches and interface cues by p0ss | CC BY-SA, credit required |
| [Inventory Sound Effects](https://opengameart.org/content/inventory-sound-effects) | Coins, potions, armor, bags and item handling sounds by artisticdude | Check page |
| [Krotos Free Sound Effects](https://www.krotosaudio.com/free-krotos-sound-effects/) | Free cinematic, weapon and monster sound packs (newsletter signup) | Free, no redistribution |
| [Lasers and Beams](https://opengameart.org/content/lasers-and-beams) | Sci-fi laser shots and energy beam sounds by Rawdanitsu | CC0 |
| [Level Up, Power Up, Coin Get (13 Sounds)](https://opengameart.org/content/level-up-power-up-coin-get-13-sounds) | Short pickup, coin and power-up jingles | CC0 |
| [Library of Game Sounds](https://opengameart.org/content/library-of-game-sounds) | Community compiled collection of general game sound effects | Varies |
| [Magic SFX: Spells, Sparkles, Teleports & Portals](https://qvantor.itch.io/magic-sfx-spells-sparkles-teleports-portals) | 21 synthesized magic spells, sparkles and teleport sounds | CC0 |
| [Mayra Free Footsteps Sound Effects](https://mayragandra.itch.io/free-footsteps-sound-effects) | Footstep foley across common indoor and outdoor surfaces | Check page |
| [Monster Sound Effects 2](https://opengameart.org/content/monster-sound-effects-2) | Additional monster growls, screeches and vocalizations by Ogrebane | CC0 |
| [Monster Sound Pack Volume 1](https://opengameart.org/content/monster-sound-pack-volume-1) | Monster roars, growls and attack sounds by Ogrebane | CC0 |
| [NASA on SoundCloud](https://soundcloud.com/nasa) | Downloadable spaceflight, launch and mission audio clips | Check page |
| [NES 8-Bit Sound Effects](https://opengameart.org/content/nes-8-bit-sound-effects) | NES chip sound effects by shiru8bit | CC0 |
| [Nox Sound Essentials Series](https://nox-sound-design.itch.io/essentials-series-sfx-nox-sound) | Over 1,600 field-recorded foley, impact, UI and environment sounds | CC0 |
| [ObsydianX Horror SFX Volume 1](https://obsydianx.itch.io/horror-sfx-volume-1) | Dark drones, stingers and retro horror sound effects | CC BY |
| [ObsydianX Interface SFX Pack 1](https://obsydianx.itch.io/interface-sfx-pack-1) | Retro and clean menu clicks, selections and UI cues | CC0 |
| [Orange Free Sounds](https://www.orangefreesounds.com/) | General sound effects, ambience and audio clips | Varies |
| [PacDV Free Sound Effects](https://www.pacdv.com/sounds/) | Interface, mechanical, ambience and everyday foley clips | Free, no redistribution |
| [plinkfx](https://github.com/maximilianfeix/plinkfx) | 300 procedural game sound effects with CLI WAV and OGG export | CC0 |
| [Pro Sound Effects Core Free Sampler](https://hello.prosoundeffects.com/core-free-sampler) | Free sampler of film and game sound effects | Free, no redistribution |
| [PSX Ambient Pack](https://captnphantom.itch.io/psx-ambient-pack) | Retro PS1-style atmospheric and liminal ambient loops | Free, no redistribution |
| [Punches, Hits, Swords and Squishes](https://opengameart.org/content/punches-hits-swords-and-squishes) | Melee punches, blade hits and wet impacts by Socapex | CC BY-SA, credit required |
| [Retro 8-Bit SFX Pack (380 Sounds)](https://alfa-afdas.itch.io/retro-8-bit-sfx-pack-380-chiptune-sound-effects-cc0) | 380 synthesized retro platformer, shooter and UI sound effects | CC0 |
| [RPG Sound Pack](https://opengameart.org/content/rpg-sound-pack) | Fantasy RPG combat, interface, spell and item sounds by artisticdude | CC0 |
| [SampleSwap](https://sampleswap.org/) | Community collection of sound effects, field recordings and samples | Varies |
| [Sci-Fi Sound Effects Library](https://opengameart.org/content/sci-fi-sound-effects-library) | Lasers, explosions, alarms and computer sounds by Little Robot Sound Factory | CC BY |
| [sfx-kit](https://github.com/wyzowl/sfx-kit) | 320 original UI, animation and transition sound effects | CC0 |
| [SoundBible](https://soundbible.com/) | Community sound clips covering animals, weapons, cartoons and foley | Varies |
| [SoundEffects+](https://www.soundeffectsplus.com/) | Free foley, UI, mechanical and everyday sound effects | Free, no redistribution |
| [SoundJay](https://www.soundjay.com/) | Everyday foley, button clicks, mechanical and nature sounds | Free, no redistribution |
| [Soundly](https://getsoundly.com/) | Sound effects desktop browser with a free cloud library | Free, no redistribution |
| [Spell Sounds Starter Pack](https://opengameart.org/content/spell-sounds-starter-pack) | Fantasy spell casts and magical impacts by p0ss | CC BY-SA, credit required |
| [Swishes Sound Pack](https://opengameart.org/content/swishes-sound-pack) | Melee weapon swings and air whooshes by artisticdude | CC0 |
| [Sword Fighter SFX Vol. 1](https://crevient.itch.io/sfx-focus-package-vol1-sword-fighter) | Sword slashes, parries, guards and fighter footsteps | Check page |
| [The Free Firearm Sound Library](https://opengameart.org/content/the-free-firearm-sound-library) | Recorded gunshots, reloads and firearm mechanical foley | CC0 |
| [Tim Beek Casual SoundFX Pack](https://timbeek.itch.io/casual-soundfx-pack) | Casual and puzzle game clicks, pops, chimes and rewards | CC BY |
| [TomMusic Free Fantasy 200 SFX Pack](https://tommusic.itch.io/free-fantasy-200-sfx-pack) | 200 fantasy combat, magic, foley and RPG sound effects | Free, no redistribution |
| [UI Sound Effects Library](https://opengameart.org/content/ui-sound-effects-library) | Interface clicks, hovers, alerts and menu cues by Little Robot Sound Factory | CC BY |
| [Uppbeat SFX](https://uppbeat.io/sfx) | Game and video sound effects with a credit-required free tier | Check page |
| [VOiD1 Gaming HALFTONE SFX Pack Lite](https://void1gaming.itch.io/halftone-sound-effects-pack-lite) | Retro arcade, UI, weapon and pickup sound effects | Free, no redistribution |
| [Wikimedia Commons Sound Effects](https://commons.wikimedia.org/wiki/Category:Sound_effects) | Openly licensed sound effects uploaded by the Wikimedia community | Varies |
| [Zombies Sound Pack](https://opengameart.org/content/zombies-sound-pack) | Zombie groans, bites and vocalizations by artisticdude | CC0 |
| [Signature Sounds](https://signaturesounds.org) | 50+ sound packs: foley, impacts, ambience and more | CC0 |
| [8-Bit Arcade SFX Free Lite](https://yetiancai.itch.io/8-bit-arcade-sfx-free-lite-24-sounds) | 24 synthesized 8-bit sounds: coins, jumps, lasers, jingles | Free |
| [Circuit UI SFX Free Sample](https://secondwindmc.github.io/circuit-ui-sfx.html) | 12 retro UI sound effects in WAV | CC0 |
| [DailySounds](https://dailysounds.org/) | Searchable sound effects with browser previews | Check page |
| [Kenney Impact Sounds](https://kenney.nl/assets/impact-sounds) | Hits and footsteps on wood, metal, glass and more | CC0 |
| [Kenney RPG Audio](https://kenney.nl/assets/rpg-audio) | Doors, books, coins, knives and cloth for RPGs | CC0 |
| [Kenney Sci-Fi Sounds](https://kenney.nl/assets/sci-fi-sounds) | Lasers, engines, force fields and explosions | CC0 |

## Music

| Name | What | License |
|---|---|---|
| [Music Loop Bundle (Abstraction)](https://tallbeard.itch.io/music-loop-bundle) | Dozens of loopable game tracks | CC0 |
| [Soundimage (Eric Matyas)](https://soundimage.org) | Hundreds of game tracks and loops | Check page |
| [OpenGameArt music](https://opengameart.org) | Community game music | Varies |
| [Incompetech (Kevin MacLeod)](https://incompetech.com/music/royalty-free/) | Hundreds of tracks in every mood | CC BY |
| [Free Music Archive](https://freemusicarchive.org) | Large library of free music | Varies |
| [Free Action Music Pack](https://void1gaming.itch.io/free-action-music-pack) | Battle and action loops | Check page |
| [16-Bit Fantasy and Adventure Music Pack](https://xdeviruchi.itch.io/16-bit-fantasy-adventure-music-pack) | SNES-style RPG and adventure tracks by xDeviruchi | Free, no redistribution |
| [16-Bit Starter Pack (Bit By Bit Sound)](https://bit-by-bit-sound.itch.io/16-bit-starter-pack) | Retro 16-bit tracks by Bert Cole | CC BY |
| [4 Chiptunes (Adventure)](https://opengameart.org/content/4-chiptunes-adventure) | Four loopable retro adventure tracks by Juhani Junkala | CC0 |
| [5 Chiptunes (Action)](https://opengameart.org/content/5-chiptunes-action) | Five fast-paced 8-bit action loops by Juhani Junkala | CC0 |
| [8 Free Horror Chiptune Tracks](https://lentikula.itch.io/8-free-horror-chiptune-tracks-loopable) | Eight loopable spooky chiptune tracks by lentikula | CC0 |
| [8-Bit Fantasy and Adventure Music Pack](https://xdeviruchi.itch.io/8-bit-fantasy-adventure-music-pack) | NES-style fantasy exploration and battle loops by xDeviruchi | CC BY-SA, credit required |
| [A Journey To Remember (Cyberleaf Studio)](https://cyberleaf.itch.io/a-journey-to-remember) | Orchestral adventure music kit by Andrea Baroni | CC BY |
| [Alkakrab](https://alkakrab.itch.io) | Fantasy RPG, sci-fi, cozy and piano free music packs | Check page |
| [BoxCat Games](https://boxcat.bandcamp.com) | Upbeat electronic and retro game soundtracks | CC BY |
| [ccMixter](https://dig.ccmixter.org) | Community music and instrumental loops under Creative Commons | Varies |
| [Chosic free music](https://www.chosic.com/free-music/all/) | Searchable background music catalog with license filters | Varies |
| [CreatorChords (Alexander Nakarada)](https://creatorchords.com) | Fantasy, medieval, folk, metal and cinematic game tracks | CC BY |
| [Darren Curtis Music](https://www.darrencurtismusic.com) | Horror, fantasy, medieval and orchestral background tracks | CC BY |
| [DavidKBD](https://davidkbd.itch.io) | Synthwave, metal, dungeon and cosmic game music packs | CC BY |
| [Eric Skiff: Resistor Anthems](https://ericskiff.com/music/) | Upbeat 8-bit chiptune tracks for retro games | CC BY |
| [Free Stock Music](https://www.free-stock-music.com) | Curated library of Creative Commons tracks by independent composers | Varies |
| [Helton Yan](https://heltonyan.itch.io) | Sci-fi horror, dark ambient and pixel RPG music packs | Check page |
| [High Quality 16-bit RPG Music](https://hydrogene.itch.io/high-quality-16-bit-music) | Twenty-eight SNES-style RPG tracks by HydroGene | CC0 |
| [JDSherbert](https://jdsherbert.itch.io) | Ambient, minigame and nostalgia game music packs | Check page |
| [Kenney Music Jingles](https://kenney.nl/assets/music-jingles) | Short musical stingers and jingles for game events and menus | CC0 |
| [Leohpaz Space Music Pack](https://leohpaz.itch.io/space-music-pack) | Ambient and electronic tracks for sci-fi and space games | Free, no redistribution |
| [Loyalty Freak Music](https://loyaltyfreakmusic.com) | Electronic, chiptune, upbeat and quirky music catalog | Check page |
| [Musopen](https://musopen.org/music/) | Public domain classical and orchestral recordings | Check page |
| [NES Shooter Music](https://opengameart.org/content/nes-shooter-music-5-tracks-3-jingles) | Five NES shoot-em-up tracks and three jingles by SketchyLogic | CC0 |
| [Not Jam Music Pack](https://not-jam.itch.io/not-jam-music-pack) | Chiptune loops made for game jams and indie games | CC0 |
| [Patrick de Arteaga](https://patrickdearteaga.com/royalty-free-music/) | Loopable arcade, chiptune, RPG and action music | CC BY |
| [PeriTune](https://peritune.com) | Orchestral, fantasy, folk, gothic and battle game tracks | CC BY |
| [Pixabay Music](https://pixabay.com/music/) | Large searchable library of music across many genres | Free, no redistribution |
| [PlayOnLoop](https://www.playonloop.com) | Short seamless music loops for menus, action and casual games | CC BY |
| [Rolemusic](https://freemusicarchive.org/music/Rolemusic/) | Retro chiptune and tracker albums for arcade and platformer games | CC BY |
| [RPG Orchestral Essentials](https://opengameart.org/content/rpg-orchestral-essentials) | Orchestral RPG themes for exploration, towns and battles | CC BY |
| [Scott Buckley](https://www.scottbuckley.com.au/library/) | Cinematic, orchestral, ambient and dramatic music library | CC BY |
| [Silverman Sound Studios](https://www.silvermansound.com/free-music) | Royalty-free tracks across cinematic, jazz, rock and ambient styles | CC BY |
| [Tabletop Audio](https://tabletopaudio.com) | Ten-minute ambient and orchestral soundscapes for fantasy and sci-fi | Free, non-commercial |
| [TeknoAXE](https://teknoaxe.com) | Large catalog of rock, metal, electronic, synth and orchestral tracks | CC BY |
| [The Game Creator's Pack (Jonathan So)](https://jonathan-so.itch.io/creatorpack) | Chiptune FamiTracker music and retro game sprites | CC0 |
| [Tim Beek Royalty Free Music Pack](https://timbeek.itch.io/royalty-free-music-pack) | Multi-genre game music bundle with loopable tracks | CC BY |
| [TomMusic Cyberpunk and Synthwave Pack](https://tommusic.itch.io/free-cyberpunk-and-synthwave-music-pack-fluorescent-horizons) | Synthwave and cyberpunk tracks for sci-fi games | Free, no redistribution |
| [VOiD1 Gaming Free Horror Music Pack](https://void1gaming.itch.io/free-horror-music-pack) | Tense horror and thriller background music loops | Check page |
| [White Bat Audio (Karl Casey)](https://whitebataudio.com) | Synthwave, cyberpunk, darksynth and horror tracks | Check page |
| [Yogi (Tronimal)](https://tronimal.itch.io) | Game Boy music packs and sound effects in UGE and WAV | CC BY |
| [CC Hound](https://cchound.com) | Curated Creative Commons music, filterable by mood and genre | Varies |
| [Free Loop Project](https://sleepfacingwest.com/) | Free music loops for games | Check page |
| [Purple Planet](https://www.purple-planet.com/) | Royalty free music tracks by mood | Check page |

## Fonts

| Name | What | License |
|---|---|---|
| [monogram](https://datagoblin.itch.io/monogram) | Monospace pixel font | CC0 |
| [Google Fonts](https://fonts.google.com) | Over 1500 font families | Free |
| [DaFont bitmap fonts](https://www.dafont.com/bitmap.php) | Pixel and bitmap fonts | Varies |
| [Public Pixel](https://ggbot.itch.io/public-pixel-font) | Clean 8x8 pixel font | CC0 |
| [m5x7](https://managore.itch.io/m5x7) | Small readable pixel font | CC0 |
| [1001 Fonts pixel fonts](https://www.1001fonts.com/pixel-fonts.html) | Over 500 pixel fonts | Varies |
| [Ark Pixel Font](https://github.com/TakWolf/ark-pixel-font) | Pan-CJK open source pixel font in 10px, 12px and 16px sizes | Free |
| [Collletttivo](https://www.collletttivo.it) | Open source display and title typefaces | Free |
| [Cozette](https://github.com/slavfox/Cozette) | Crisp bitmap pixel font for UI and terminals | Free |
| [Departure Mono](https://departuremono.com) | Retro-futuristic monospace pixel font | Free |
| [Fibberish](https://caffinate.itch.io/fibberish) | Chunky 7x9 pixel font for UI and speech bubbles | CC0 |
| [Font End Dev (jeti)](https://fontenddev.com/fonts) | Over 35 pixel fonts in fantasy, sci-fi and retro styles | CC BY |
| [Font Library](https://fontlibrary.org/) | Directory of libre and open source fonts | Varies |
| [Font Squirrel](https://www.fontsquirrel.com/) | Curated directory of free commercial-use fonts | Varies |
| [Fontshare](https://www.fontshare.com/) | Free display and body typefaces for commercial projects | Free, no redistribution |
| [Fusion Pixel Font](https://github.com/TakWolf/fusion-pixel-font) | Multilingual pixel font in 8px, 10px and 12px sizes | Free |
| [Humble Fonts (Free)](https://somepx.itch.io/humble-fonts-free) | Free sampler of RPG pixel fonts by somepx | Check page |
| [Kenney Fonts](https://kenney.nl/assets/kenney-fonts) | Pixel and bold display fonts for game UIs | CC0 |
| [LanaPixel](https://opengameart.org/content/lanapixel-localization-friendly-pixel-font) | Localization-friendly pixel font covering Latin, Cyrillic and CJK | CC BY |
| [m3x6](https://managore.itch.io/m3x6) | Compact pixel font for low-resolution games | Check page |
| [m6x11](https://managore.itch.io/m6x11) | Chunky readable pixel font for menus and dialogue | Check page |
| [Monocraft](https://github.com/IdreesInc/Monocraft) | Blocky pixel monospace font | Free |
| [NB Pixel Font Bundle](https://nimblebeastscollective.itch.io/nb-pixel-font-bundle) | 20 pixel fonts with built-in game icon glyphs | CC0 |
| [NB Pixel Font Bundle 2](https://nimblebeastscollective.itch.io/nb-pixel-font-bundle-2) | Second bundle of 20 public domain pixel fonts | CC0 |
| [Not Jam Font Pack](https://not-jam.itch.io/not-jam-font-pack) | Collection of around 30 pixel fonts in varied styles | CC0 |
| [Open Foundry](https://open-foundry.com/) | Curated catalog of open source fonts | Varies |
| [Peaberry Pixel Font](https://emhuo.itch.io/peaberry-pixel-font) | Rounded readable pixel font for UI and dialogue | Free |
| [Silver](https://poppyworks.itch.io/silver) | Multilingual pixel font with embedded controller glyphs | CC BY |
| [Thaleah](https://tinyworlds.itch.io/free-pixel-font-thaleah) | Bold fantasy-style pixel display font | CC BY |
| [The League of Moveable Type](https://www.theleagueofmoveabletype.com/) | Open source display and UI fonts | Free |
| [The Oldschool PC Font Resource](https://int10h.org/oldschool-pc-fonts/) | Bitmap fonts from classic DOS and home computers | CC BY-SA, credit required |
| [Three Little Bitmap Fonts](https://opengameart.org/content/three-little-bitmap-fonts) | Three tiny bitmap pixel fonts by Buch | CC0 |
| [Uncut](https://uncut.wtf) | Contemporary open source display and sans fonts | Varies |
| [V3X3D](https://v3x3d.itch.io) | Fantasy, retro and micro pixel font packs | Check page |
| [Velvetyne Type Foundry](https://velvetyne.fr/) | Open source display and stylized typefaces | Varies |
| [Bitmap Fonts (ianhan)](https://github.com/ianhan/BitmapFonts) | Bitmap fonts collected from demoscene archives | Check page |

## Tools to make your own

| Name | What | License |
|---|---|---|
| [ChipTone](https://sfbgames.itch.io/chiptone) | Retro sound effect generator, sounds you make are CC0 | Free |
| [jsfxr](https://sfxr.me) | Browser sound effect generator | Free |
| [Bfxr](https://www.bfxr.net) | Sound effect generator | Free |
| [Piskel](https://www.piskelapp.com) | Browser pixel art and animation editor | Free |
| [LibreSprite](https://libresprite.github.io) | Desktop pixel art and animation editor | Free |
| [Tiled](https://www.mapeditor.org) | Tile map editor | Free |
| [LDtk](https://ldtk.io) | Modern 2D level editor | Free |
| [Blockbench](https://www.blockbench.net) | Low poly 3D modeling and animation | Free |
| [Pixel Planet Generator](https://deep-fold.itch.io/pixel-planet-generator) | Make animated pixel planets in the browser | Free |
| [Space Background Generator](https://deep-fold.itch.io/space-background-generator) | Make pixel space backgrounds in the browser | Free |
| [Audacity](https://www.audacityteam.org) | Open-source audio recorder and editor for sound effects and loops | Free |
| [Azgaar's Fantasy Map Generator](https://azgaar.github.io/Fantasy-Map-Generator/) | Browser procedural fantasy world and continent map generator | Free |
| [BeepBox](https://www.beepbox.co) | Browser chiptune and instrumental loop composer | Free |
| [BitFontMaker2](https://www.pentacom.jp/pentacom/bitfontmaker2/) | Browser bitmap pixel font editor | Free |
| [Blender](https://www.blender.org) | Open-source 3D modeling, sculpting, rigging and animation suite | Free |
| [Bosca Ceoil Blue](https://yurisizov.itch.io/boscaceoil-blue) | Open-source remake of the grid-based game music loop maker | Free |
| [Dust3D](https://dust3d.org) | Open-source 3D modeler with auto-rigging and UV unwrapping | Free |
| [Effekseer](https://effekseer.github.io/en/) | Open-source 2D and 3D particle effect editor with engine plugins | Free |
| [FamiStudio](https://famistudio.org) | Open-source NES and Famicom chiptune music editor | Free |
| [FontForge](https://fontforge.org) | Open-source desktop font editor for outline and bitmap fonts | Free |
| [Free Texture Packer](https://github.com/odrick/free-tex-packer) | Open-source sprite sheet and texture atlas packer | Free |
| [Furnace](https://github.com/tildearrow/furnace) | Open-source multi-system chiptune tracker for retro sound chips | Free |
| [GIMP](https://www.gimp.org) | Open-source raster image, sprite and texture editor | Free |
| [Goxel](https://goxel.xyz) | Open-source cross-platform 3D voxel editor | Free |
| [GrafX2](https://gitlab.com/GrafX2/grafX2) | Classic open-source indexed-color bitmap pixel art editor | Free |
| [GraphicsGale](https://graphicsgale.com/us/) | Freeware Windows pixel art and frame animation editor | Free |
| [hUGETracker](https://github.com/SuperDisk/hUGETracker) | Open-source music tracker built for Nintendo Game Boy audio | Free |
| [Inkscape](https://inkscape.org) | Open-source vector editor for UI, icons and 2D game art | Free |
| [Instant Meshes](https://github.com/wjakob/instant-meshes) | Open-source automatic quad retopology tool for 3D models | Free |
| [Krita](https://krita.org) | Open-source digital painting and 2D frame-by-frame animation tool | Free |
| [LabChirp](https://labbed.net/software/labchirp/) | Lightweight Windows generator for retro and sci-fi sound effects | Free |
| [Laigter](https://azagaya.itch.io/laigter) | Open-source normal, specular and parallax map generator for 2D sprites | Free |
| [Leshy SpriteSheet Tool](https://www.leshylabs.com/apps/sstool/) | Browser sprite sheet packer and atlas generator | Free |
| [LMMS](https://lmms.io) | Open-source digital audio workstation for composing game music | Free |
| [Lospec Pixel Editor](https://lospec.com/pixel-editor) | Lightweight browser pixel art editor with built-in palettes | Free |
| [MagicaVoxel](https://ephtracy.github.io) | Free voxel model editor and path-tracing renderer | Free |
| [Material Maker](https://www.materialmaker.org) | Open-source node-based procedural PBR texture generator | Free |
| [MeshLab](https://www.meshlab.net) | Open-source 3D mesh cleaning, decimation and processing tool | Free |
| [MilkyTracker](https://milkytracker.org) | Open-source cross-platform Fasttracker II chiptune tracker | Free |
| [MuseScore Studio](https://musescore.org) | Open-source music notation and orchestral composition software | Free |
| [NormalMap-Online](https://cpetry.github.io/NormalMap-Online/) | Browser generator for normal, displacement, specular and AO maps | Free |
| [Ogmo Editor 3](https://ogmo-editor-3.github.io) | Open-source 2D tile and entity level editor | Free |
| [OpenMPT](https://openmpt.org) | Open-source Windows module tracker for MOD, XM, S3M and IT files | Free |
| [OpenToonz](https://opentoonz.github.io/e/) | Open-source 2D hand-drawn and cutout animation software | Free |
| [Pixelorama](https://pixelorama.org) | Open-source desktop and browser pixel art and sprite editor | Free |
| [PixiEditor](https://pixieditor.net) | Open-source 2D pixel, vector and procedural graphics editor | Free |
| [Pixilart](https://www.pixilart.com) | Browser pixel art drawing and animation tool | Free |
| [rFXGen](https://raylibtech.itch.io/rfxgen) | Simple retro sound effect generator by raylib technologies | Free |
| [Sonic Pi](https://sonic-pi.net) | Open-source live coding synthesizer for electronic music and loops | Free |
| [Sprite Fusion](https://www.spritefusion.com) | Browser 2D tilemap editor with auto-tiling and engine export | Free |
| [SunVox](https://warmplace.ru/soft/sunvox/) | Modular synthesizer and pattern tracker, free on desktop | Free |
| [Surge XT](https://surge-synthesizer.github.io) | Open-source hybrid wavetable and FM synthesizer plugin | Free |
| [TIC-80](https://tic80.com) | Open-source fantasy computer with built-in sprite, map and music editors | Free |
| [TreeIt](https://www.evolved-software.com/treeit/treeit) | Free 3D tree and foliage generator with mesh export | Free |
| [TrenchBroom](https://trenchbroom.github.io) | Open-source 3D brush level editor for Quake, Godot and Unity | Free |
| [UltraBox](https://ultraabox.github.io) | BeepBox mod supporting custom samples and extra synths | Free |
| [VRoid Studio](https://vroid.com/en/studio) | Free 3D anime-style character creator with VRM export | Check page |
| [Watabou's Procgen Arcana](https://watabou.github.io) | Browser generators for medieval cities, villages and dungeons | Free |
| [FreeMoCap](https://freemocap.org) | Free motion capture from ordinary webcams | Free |

## Other curated lists

| Name | What |
|---|---|
| [jammyfu/awesome-game-assets](https://github.com/jammyfu/awesome-game-assets) | Assets and tools with previews and license notes |
| [teamgravitydev/gamedev-free-resources](https://github.com/teamgravitydev/gamedev-free-resources) | Free art, sound and music sources |
| [Tiddybub/2d-assets](https://github.com/Tiddybub/2d-assets) | CC0 2D assets sorted by genre |
| [Kavex/GameDev-Resources](https://github.com/Kavex/GameDev-Resources) | Big list of game dev resources |
| [Calinou/awesome-gamedev](https://github.com/Calinou/awesome-gamedev) | Free software and free culture resources |
| [ellisonleao/magictools](https://github.com/ellisonleao/magictools) | Game development tools and resources |

## License of this list

The list itself is released under [CC0](LICENSE). Each linked asset keeps its own license.
