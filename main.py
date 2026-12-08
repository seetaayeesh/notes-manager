"""Create, view, and edit UTF-8 notes from the terminal."""

import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

NOTES = Path.home() / ".local" / "share" / "notes-manager" / "notes"
RESERVED = {"CON", "PRN", "AUX", "NUL"}
RESERVED.update(f"{prefix}{number}" for prefix in ("COM", "LPT") for number in "123456789¹²³")
MENU = "\n1. Create a note\n2. View a note\n3. Edit a note\n4. Exit"


def read_line(prompt=""):
    while True:
        print(prompt, end="", flush=True)
        line = sys.stdin.buffer.readline()
        if not line:
            raise EOFError
        try:
            return line.decode(sys.stdin.encoding or "utf-8").rstrip("\r\n")
        except UnicodeDecodeError:
            print("Invalid text encoding. Enter the line again.")


def replace_text(path, text):
    # Finish writing a temporary sibling before replacing the original.
    staged = NamedTemporaryFile(dir=path.parent, delete=False)
    temp = Path(staged.name)
    try:
        with staged:
            staged.write(text.encode("utf-8"))
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def note_path(title):
    title = title.strip()
    if (not title or len(title) > 80 or title.endswith(".")
            or any(char in '<>:"/\\|?*' or ord(char) < 32 for char in title)):
        raise ValueError("Invalid title. Use 1–80 characters and avoid path punctuation.")
    filename = "-".join(title.split())
    if filename.split(".", 1)[0].upper() in RESERVED:
        raise ValueError("Invalid title. This name is reserved.")
    return NOTES / f"{filename}.txt"


def read_note():
    print("Enter your note. Type END on its own line to save.")
    lines = []
    while True:
        line = read_line()
        if line == "END":
            return "\n".join(lines)
        lines.append(line)


def create_note():
    path = note_path(read_line("Title: "))
    if path.exists() or path.is_symlink():
        print("A note with that title already exists.")
        return
    content = read_note()
    # Exclusive creation also guards against a duplicate added while typing.
    with path.open("x", encoding="utf-8") as file:
        file.write(content)
    print("Note saved.")


def open_note(edit=False):
    notes = sorted(
        (path for path in NOTES.glob("*.txt") if path.is_file() and not path.is_symlink()),
        key=lambda path: path.name.casefold(),
    )
    if not notes:
        print("No notes found.")
        return
    for index, path in enumerate(notes, start=1):
        print(f"{index}. {path.stem}")
    try:
        index = int(read_line("Note number: "))
        if not 1 <= index <= len(notes):
            raise ValueError
    except ValueError:
        print("Choose a number from the list.")
        return
    path = notes[index - 1]
    print(path.read_text(encoding="utf-8") or "(Empty note)")
    if edit:
        replace_text(path, read_note())
        print("Note updated.")


def main():
    NOTES.mkdir(parents=True, exist_ok=True)
    actions = {"1": create_note, "2": open_note, "3": lambda: open_note(edit=True)}
    while True:
        print(MENU)
        choice = read_line("Choose 1–4: ").strip()
        if choice == "4":
            print("Goodbye!")
            return
        action = actions.get(choice)
        if action is None:
            print("Choose a number from 1 to 4.")
            continue
        try:
            action()
        except FileExistsError:
            print("A note with that title already exists.")
        except UnicodeError:
            print("Unable to read or save the note as UTF-8.")
        except (ValueError, OSError) as error:
            print(error)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
    except OSError as error:
        print(f"Unable to open the notes directory: {error}")
