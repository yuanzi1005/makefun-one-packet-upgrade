# Entry for "One Packet, One Genius Upgrade" (make.fun).
# Running this file emits one sentence naming the single best
# upgrade for a packet of instant noodles: printed to stdout and,
# when the judging sandbox provides /input or /output, also saved
# as entry.txt.
import os

# The upgrade is a jammy egg stirred through at the end: the yolk
# emulsifies the broth into a glossy sauce, which is the one move
# that makes a packet taste cooked rather than rehydrated.
# Revised once so the sentence stays vivid but practical.
ENTRY = (
    "Stir a jammy egg through the hot noodles off the heat, and "
    "the yolk turns the packet broth into a glossy, silky sauce "
    "that clings to every strand like it came from a ramen bar."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
