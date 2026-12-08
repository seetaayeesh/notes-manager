# Notes Manager

[راهنمای فارسی](README_FA.md)

Create, view, and edit multiline notes from the terminal. Notes are saved as UTF-8 text files, so they can contain Persian and English.

## Quick install on Ubuntu

Use Python 3.8 or newer and `curl`.

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/seetaayeesh/notes-manager/main/install.sh | bash'
```

Run `~/.local/bin/notes-manager`. Repeat the install command to update. From a local copy, use `python3 main.py` on Linux or macOS and `py main.py` on Windows. The program uses only the Python standard library.

## Use the menu

1. Choose `1`, enter a title, then write your note. Type `END` on its own line to save.
2. Choose `2` and enter a note number to read the saved text.
3. Choose `3` and enter a note number to replace its contents. Type `END` to save.
4. Choose `4` to exit.

Notes are stored in `~/.local/share/notes-manager/notes`. For example, `Class notes` becomes `Class-notes.txt`. Titles with the same filename cannot overwrite an existing note.

[MIT license](LICENSE)
