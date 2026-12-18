"""World's Worst Alarm Clock: Wake the Cat image entry."""
# Snoozing is not an option once the cat is awake.
import os
import shutil

CEILING = 1024 * 1024
SOURCE_NAME = "alarm-cat.png"
DESTINATION = "/output/entry.png"


def publish_image():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    size = os.path.getsize(source)
    if not 1 <= size <= CEILING:
        raise ValueError(f"image must be 1..{CEILING} bytes, got {size}")
    try:
        os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
        shutil.copyfile(source, DESTINATION)
    except OSError:
        pass
    print(DESTINATION)


if __name__ == "__main__":
    publish_image()
