# Render Preflight
Render Preflight is an idea for an open-source tool that helps independent 3D artists catch scene setup problems before starting a render.
**Status — Idea stage.** This repository describes the proposed tool and its initial scope. There is no working prototype or release yet.
## Motivation
I work in 3D animation and share examples of my work on [HOWLIO](https://www.instagram.com/howlio.tr/). A missing texture, a wrong frame range, or an unset output path can turn a long render into a job you have to run again. I want a quick way to check for these problems before sending a scene to render.
I plan to use scenes from my own animation workflow to decide which checks are worth building and to test the first prototype.
## Planned checks
- **Texture files** — Flag texture references that point to missing files.
- **Frame range** — Compare the scene's render range with the range the artist intends to render.
- **Output path** — Flag a missing output path before the render starts.
The first version would report what it finds so the artist can review each warning and decide how to fix it.
## First milestone
Build a prototype that runs these three checks on a single scene and returns a readable report. Publish a small sample scene with intentional setup problems so other artists can try the checks without using production files.
## Feedback
If you work in 3D animation, I'd like to hear what setup mistakes have cost you a render. Open a GitHub issue with the software you use, what went wrong, and what warning would have helped you catch it earlier.
