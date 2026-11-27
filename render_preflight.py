"""Run from Blender's Text Editor and read the report in the system console."""

from pathlib import Path

import bpy


# Set this to (first_frame, last_frame) to check an intended render range.
EXPECTED_FRAME_RANGE = None


def check_scene(scene):
    warnings = []

    for image in bpy.data.images:
        # Generated, packed, and multi-file images need no single-file check.
        if image.source != "FILE" or image.packed_file:
            continue

        if not image.filepath:
            warnings.append(f"Image '{image.name}' has no file path.")
            continue

        if image.filepath.startswith("//") and not (bpy.data.filepath or image.library):
            warnings.append(f"Save the blend file to resolve image '{image.name}'.")
            continue

        path = bpy.path.abspath(image.filepath, library=image.library)
        if not Path(path).is_file():
            warnings.append(f"Missing image file for '{image.name}': {path}")

    actual_range = (scene.frame_start, scene.frame_end)
    if actual_range[0] > actual_range[1]:
        warnings.append(f"Invalid render frame range: {actual_range}.")
    if EXPECTED_FRAME_RANGE is not None and actual_range != EXPECTED_FRAME_RANGE:
        warnings.append(
            f"Render frame range {actual_range} differs from "
            f"the expected range {EXPECTED_FRAME_RANGE}."
        )

    output = scene.render.filepath
    if not output.strip():
        warnings.append("The render output path is empty.")
    elif output.startswith("//") and not bpy.data.filepath:
        warnings.append("Save the blend file to resolve the relative render output path.")

    return warnings


def main():
    scene = bpy.context.scene
    warnings = check_scene(scene)
    print(f"\nRender Preflight | {scene.name} | frames {scene.frame_start}-{scene.frame_end}")
    for warning in warnings:
        print(f"- {warning}")
    if not warnings:
        print("No problems found in the checks performed.")
    print(f"{len(warnings)} warning(s).")


if __name__ == "__main__":
    main()
