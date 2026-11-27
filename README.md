# Pug Parlor

A cozy click-and-serve time-management game about running a daycare for very snorty pugs.

**Play it:** https://feetball.github.io/pug-parlor/

## How to play

- Tap a pug waiting at the door to seat it on a clean cushion.
- Its thought bubble shows what it wants. Grab that from the counter, then tap the pug.
- Belly rubs need no item: tap the pug 5 times.
- Happy pugs shed on their way out. Tap the cushion to tidy it.
- Serve quickly for combos. Patient pugs tip more.
- Reach the day's treat goal, then spend treats on upgrades and decor in the shop.

Name your own pug and pick its coat on the start screen. It visits once a day wearing a crown and tips triple.

Keys `1`–`5` grab items from the counter. Progress is saved in your browser.

## Tech

One self-contained `index.html`: plain HTML, CSS and JavaScript, no build step. Pugs are drawn in SVG,
and all sounds (including the snorts) are synthesized in the browser with the Web Audio API.
