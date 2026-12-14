# THE GRID — ADHD Friendly SaaS

> **A website you can read in 3 seconds.** The Grid is the design system behind [tdilabs.net](https://tdilabs.net/) — a 3×3 **grid** of squares, **big text**, the **logo as a landmark**, and a **different colour for every idea**, one action per square, no scrolling on desktop. Built by [T.D.I Labs](https://github.com/TDI-labs) (Sydney, Australia) for the 1-in-40 adults whose brains work like ours.

**This repo is a showcase, not a codebase.** One README. No source. Look at the live site, take the rules, build your own.

![THE GRID — tdilabs.net on desktop: a 3×3 grid of big colour-coded squares](images/grid-desktop.png)

<p align="center"><img src="images/grid-phone-frame.png" width="220" alt="The same grid on a phone, 2 squares per row — the installed app"> <img src="images/grid-tablet.png" width="420" alt="The same grid on a tablet, 3×3"></p>

**TL;DR — 30 seconds.** 1 in 40 adults has ADHD. Busy sites lose them in 3 seconds. We built tdilabs.net as **a grid**: 9 squares, one word each, 92 px type, a colour per idea, no scroll — and it **installs as an app from the URL, no APK**. This README shows how, with the evidence, so your business can do the same. Free to copy.

---

## Why this matters (the numbers)

| Fact | Source |
|---|---|
| ADHD affects **5.9 % of children/adolescents and 2.5 % of adults** — 208 evidence-based conclusions | [World Federation of ADHD International Consensus Statement, *Neurosci Biobehav Rev* 2021](https://www.sciencedirect.com/science/article/pii/S014976342100049X) |
| ADHD **costs society hundreds of billions of dollars every year**, worldwide | [WFADHD International Consensus Statement: 2026 Update](https://www.sciencedirect.com/science/article/pii/S0149763426005415) |
| **WCAG 2.2** added cognitive criteria: *consistent help (3.2.6)* and *redundant entry (3.3.7)* — cognitive load is now a formal accessibility requirement | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) |
| Australian sites: focus order, touch targets and consistency are expected, not optional | [WCAG compliance guide for Australian websites, 2026](https://www.whitepeakdigital.com/blog/wcag-compliance-guide/) |

**1 in 40 adults** is your customer, your client, your staff. A busy interface loses them in the first three seconds. A grid does not.

---

## What The Grid is — 7 rules, all visible on tdilabs.net

Measured live on the site (desktop 1889 px / tablet 790 px / phone 402 px). *Every screenshot on this page is the real site.*

| # | Rule | How it looks on tdilabs.net |
|---|---|---|
| **1** | **The Grid.** Everything lives in squares. Nothing floats. | **9 squares, exactly 3 columns × 3 rows** on desktop and tablet. 2 per row on phone. Zero scroll on desktop. |
| **2** | **Big words.** The word *is* the button. | Title words at **92 px** desktop (scaled cleanly to 75 → 56 px on tablet/phone, never below 40 px). |
| **3** | **One square = one job.** One idea, one tap. | Every square has a single headline word — *BUILD*, *Insights*, *LEARN*, *Council*. No menus inside squares. |
| **4** | **Colour = meaning.** A colour per idea, repeated everywhere. | **5 distinct accent hues** on the home grid: purple (AI), green (learn/gaming), gold (partners), red (OS), cyan (lines). Same colour = same idea on every page. |
| **5** | **Logos and words as landmarks.** One logo square anchors the grid; words do the rest. | The T.D.I Labs logo sits in the centre square — a fixed landmark you learn in one visit. |
| **5b** | **Kicker → word → tagline.** Same shape every time. | Every square reads top-to-bottom in the same order. Learn it once, read all nine. |
| **6** | **Quiet lines.** Thin 1 px cyan grid lines, dark card, one glow. | No borders-in-borders, no badges fighting badges. The glow marks *what you can press*. |
| **7** | **The website is the app.** Open the URL → *Add to Home Screen* → it runs full-screen like an app. **No APK, no app store, no download.** | Live on tdilabs.net: an installable web app (manifest + app icons + standalone display). An Android APK with extra ADHD tools is **coming soon** — the website already *is* the app. |

> **Why no APK first:** an ADHD user's path to your product should be *one tap on a link*, not *store → search → install → update → sign in*. The website installs itself. The APK comes later with more ADHD features — not as the entry gate.

---

## Before → After (what a business changes)

| Old site | The Grid |
|---|---|
| Hero banner, 3 paragraphs, a carousel | One 3×3 grid |
| 14 px body text | 92 px title words, 15 px minimum for anything secondary |
| 6 colours that mean nothing | 5 colours, each pinned to one idea |
| Menu with 9 items and sub-menus | 9 squares, each is a menu of one |
| Scroll to find | Fits on one screen (desktop/tablet) |
| Download our app (store, login, update) | Tap "Add to Home Screen". Done. |

---

## How to steal this (no code required)

1. **Draw a 3×3 grid.** Put your nine most important actions in it. If you have ten, you have eight.
2. **Write one word per square.** Then a 3–5 word tagline. Then stop.
3. **Pick 5 colours.** One per idea. Reuse them on every page.
4. **Make the word the button.** Big, gradient, glowing. The whole square is tappable.
5. **Same shape every square.** Kicker (17 px) → word (92 px) → tagline (15 px).
6. **Dark card, thin lines, one glow.** Remove everything that doesn't glow.
7. **Ship it as an installable web app.** Manifest, icon, service worker. No store.

That is the whole system. It is short on purpose.

---

## Why Australian (and every) business should care

- **Reach:** 2.5 % of adults = ~500 k Australians who bounce off busy sites in seconds. That is a market, not a niche.
- **Compliance is heading your way:** WCAG 2.2's cognitive criteria are already the benchmark in Australian accessibility guidance.
- **It is cheaper:** nine squares and five colours is less design, less code, less maintenance than a traditional site.
- **Everyone wins:** a site that works for ADHD brains is faster for *every* brain. Big targets help thumbs; one job per screen helps someone on a train; no scroll helps someone in a hurry.

---

## The showcase — see it live

**This repo exists to show the website off.** Open it, install it, count the seconds to your first tap.

**[tdilabs.net](https://tdilabs.net/)** — open it on a laptop, a tablet and a phone. Same nine ideas, same colours, same order, reshaped 3×3 → 2×4. That is The Grid.

More from T.D.I Labs: [github.com/TDI-labs](https://github.com/TDI-labs)

---

## License & credit

- **The design rules are free to use** — copy them, ship them, no permission needed.
- **No code in this repo.** The implementation is T.D.I Labs' own.
- Text © 2026 Robert Shields Jr. McDougall / T.D.I Labs, Sydney. Built with AI assistance (Echo, T.D.I Labs' in-house agent).

*Made for every kid who got told "just focus".*
