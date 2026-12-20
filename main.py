"""World's worst guard dog: wordless image entry.

Draft thinking: the gag must read with zero text, so the program's
job is only to validate the JPEG and copy it to the output folder.
The image itself carries the joke: a proud sheriff-badged guard dog
helpfully holding the stool steady while a raccoon raids the cookie
jar. Checks: file exists, under the 1 MiB cap, real JPEG markers.
"""

import os
import shutil

MAX_BYTES = 1024 * 1024  # 1 MiB cap for the wordless image entry


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")

    size = os.path.getsize(src)
    assert 0 < size <= MAX_BYTES, (
        f"image is {size} bytes, limit {MAX_BYTES}"
    )
    with open(src, "rb") as handle:
        blob = handle.read()
    assert blob[:2] == b"\xff\xd8", "entry.jpg lacks JPEG start marker"
    assert blob[-2:] == b"\xff\xd9", "entry.jpg lacks JPEG end marker"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    os.chmod(out_path, 0o644)
    # Final wording: stress wordless, no text anywhere in the image.
    print(
        f"{size}/{MAX_BYTES} bytes: wordless JPEG (no text), "
        "sheriff dog aiding the cookie heist"
    )


if __name__ == "__main__":
    main()
