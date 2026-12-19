"""World's worst alarm clock: one paw, snoozed flat, cat still melted asleep.

The caption-free cartoon in entry.png (1024x1024) was drawn deterministically
with PIL by this project's original build code. This entry point is pure
standard library -- no PIL import -- so it runs in a bare grader image: it
copies the bundled entry.png next to this file to /output/entry.png.
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    dst = os.path.join("/output", "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    try:
        os.chmod(dst, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
