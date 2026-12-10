"""One Line, One Whole Story: Rosa's ring, lost and secretly redeemed."""

from pathlib import Path

LINE = "At nine, Rosa pawned her mother's ring for a train ticket to find the father who'd left; at forty-nine, burying that father, she found the ring in his coat pocket, with her pawn ticket, paid off the day after she left."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
