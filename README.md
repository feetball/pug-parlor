# Sophie's Pug Parlor

A cozy click-and-serve time-management game. Sophie the pug runs the coziest pug daycare in town,
and you help her look after her very snorty guests.

**Get it on itch.io:** https://feetballz.itch.io/sophies-pug-parlor

## How to play

- Tap a pug waiting at the door to seat it on a clean cushion.
- Its thought bubble shows what it wants. Grab that from the counter, then tap the pug.
- Belly rubs need no item: tap the pug 5 times.
- Happy pugs shed on their way out. Tap the cushion to tidy it.
- Serve quickly for combos. Patient pugs tip more.
- Tap Sophie on her throne for cuddles. When her love meter fills, she blesses the parlor:
  every pug calms down and tips double for 12 seconds. Then she takes a royal nap.
- Sometimes Sophie gets a reverse sneeze (loud, honking breaths in, common in pugs). Rub the glowing
  spot on her throat until she calms down. While she's honking, the other pugs get worried and lose
  patience faster.
- Reach the day's treat goal, then spend treats on upgrades and decor in the shop.

Between days, spend treats in the shop:

- **Treats** are one-time helpers you keep in your treat bag (up to 5 each) and tap during a day:
  calming chews (+40 patience for every pug), doorbell snooze (no arrivals for 15 s), Sophie's
  favorite biscuit (half her love meter) and golden kibble (next 3 happy pugs pay double).
- **Upgrades** change how you play: extra cushions, a treat apron, memory-foam stuffing, the
  snore-wave radio, a turbo pupcake oven, double scoop, belly-rub mitt, robo-vac, cozy welcome mat,
  tip jar, combo collar, royal throne pillow, neck massager and Sophie's velvet brush.
- **Decor** adds 5% to tips per item: rug, string lights, plant, Sophie's portrait, neon sign,
  bone wall clock, pawty balloons and a bubble machine.

Pick Sophie's coat color and a difficulty on the start screen:

| Difficulty | Pugs waiting at the door | Arrivals | Daily goal | Tips |
|---|---|---|---|---|
| Relaxed | up to 2 | slower, very patient pugs | 80% | normal |
| Normal | up to 3 | normal | normal | normal |
| Busy | up to 4 | faster | 130% | +25% |
| Pug Frenzy | up to 5 | much faster | 160% | +50% |

 Keys `1`–`5` grab items from the counter.
Progress is saved in your browser.

## Tech

A single `src/game.html` (plain HTML, CSS and JavaScript, no framework) plus `pug-sounds.wav` and
the rendered pug images in `pugs/`. The pugs were rendered in Blender from a scanned 3D pug model,
re-textured for four coat colors and dressed in bandanas (and, for Sophie, a crown and bow). If the sound file can't load, the game falls back to pug sounds synthesized
in the browser with the Web Audio API.

## Sound credits

These recordings are public domain (CC0) from [Freesound](https://freesound.org). No attribution is
required, but thank you to:

- [Pug dog sleep snore](https://freesound.org/people/samueljustice00/sounds/156597/) by samueljustice00 (snores)
- [BulldogSnort.wav](https://freesound.org/people/GB01/sounds/156442/) by GB01 (snorts)
- [Pug Dog Grunts, Breaths, Snarls](https://freesound.org/people/EpicWizard/sounds/377001/) by EpicWizard (snorts, grumpy grunts)
- [Dog sniffing.wav](https://freesound.org/people/jedg/sounds/505821/) by jedg (sniffs)
- [Dog Huffing](https://freesound.org/people/mhtaylor67/sounds/126037/) by mhtaylor67 (sniffs)

Sophie's reverse sneeze comes from
[Pug reverse sneezing after a bath](https://commons.wikimedia.org/wiki/File:Pug_reverse_sneezing_after_a_bath.ogv)
by theeternalteambme, licensed [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Short clips of its audio
were cut out, normalized and resampled for the game.

## Model credit

The pugs are rendered from [Perro Pug Sentado 01](https://sketchfab.com/3d-models/da7ff2ec78634c838396ea2846dceb44)
by sergiopz32.sp, licensed CC BY (via Sketchfab and the Objaverse dataset). The model was re-textured
(its original scarf replaced with a plain bandana, coat colors changed), given new eyes and accessories,
and rendered to images.

## Building

The game lives in `src/game.html`. Run `python3 build.py` to produce:

- `index.html`, `sw.js`, `manifest.webmanifest`: the GitHub Pages site, which sends visitors to the
  itch.io page (and clears the offline copy from browsers that installed the old site).
- `dist/offline/`: a download that runs by opening `index.html` in any browser, no internet needed.
- `dist/itch-demo/` and `dist/sophies-pug-parlor-demo.zip`: the free browser demo on itch.io (days 1
  and 2). Update it with `butler push dist/itch-demo feetballz/sophies-pug-parlor:html5`.
- `dist/desktop-app/`: the files the Windows desktop app loads.

Windows desktop app (Electron): `cd desktop && npm install && npm run build:winzip`
(output in `dist/desktop/`).

Store images (cover, hero, screenshots) are in `store/`.

`privacy.html` and `support.html` are the App Store privacy policy and support pages, served by GitHub
Pages at https://feetball.github.io/sophies-pug-parlor/privacy.html and `/support.html`.

The iPhone and iPad app (`mobile/`, Capacitor) is landscape-only on iPhone. In the phone and tablet apps the
960x600 parlor widens to fill wide screens (see `fit()` in `src/game.html`).
