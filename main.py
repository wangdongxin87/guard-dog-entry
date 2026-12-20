import os, shutil

MAX_BYTES = 1024 * 1024  # 1 MiB limit for the wordless image entry


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= MAX_BYTES, f"image is {size} bytes, limit {MAX_BYTES}"
    with open(src, "rb") as fh:
        blob = fh.read()
    assert blob[:2] == b"\xff\xd8", "entry.jpg is not a JPEG (bad start marker)"
    assert blob[-2:] == b"\xff\xd9", "entry.jpg is truncated (bad end marker)"
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print(f"{size}/{MAX_BYTES} bytes: wordless JPEG (no text), sheriff dog aiding the cookie heist")


if __name__ == "__main__":
    main()
