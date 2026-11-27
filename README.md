# Render Preflight
Render Preflight is an early Blender prototype that helps independent 3D artists catch scene setup problems before starting a render.
**Status — Early prototype.** The first version runs as a Python script in Blender’s Text Editor.
## Motivation
I work in 3D animation and share examples of my work on [HOWLIO](https://www.instagram.com/howlio.tr/). A missing texture, a wrong frame range, or an unset output path can turn a long render into a job you have to run again. I want a quick way to check for these problems before sending a scene to render.
I plan to test the prototype on scenes from my own animation workflow.
## Run in Blender

1. Download [`render_preflight.py`](render_preflight.py) and open the scene you want to check in Blender. Save the `.blend` file first if it uses relative paths.
2. Switch to the **Scripting** workspace. In the **Text Editor**, choose **Open** and load `render_preflight.py`.
3. To compare the scene’s render range with your intended range, set `EXPECTED_FRAME_RANGE` near the top of the script (for example, `(1, 120)`). Leave it as `None` to skip the comparison.
4. Click **Run Script** in the Text Editor. Read the report in the terminal that launched Blender or, on Windows, open **Window → Toggle System Console**.

## Checks

- **Images** — Reports missing external single-file images referenced in the `.blend` file. It skips packed images, sequences, and tiled textures.
- **Frame range** — Reports an invalid start/end range or a mismatch with the optional expected range.
- **Output path** — Flags an empty output path or a relative output path in an unsaved scene.

The script reports warnings without changing the scene or starting a render.

## Feedback
If you work in 3D animation, I'd like to hear what setup mistakes have cost you a render. Open a GitHub issue with the software you use, what went wrong, and what warning would have helped you catch it earlier.
