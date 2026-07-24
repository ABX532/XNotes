# 📝 XNotes

A lightweight terminal note-taking application for Linux.

XNotes lets you create, browse, edit, rename, and delete Markdown notes directly from your terminal using an interactive interface powered by `curses` and `nano`.

---

## Features

- 📝 Create Markdown notes
- 📂 Browse all saved notes
- ✏️ Edit notes with Nano
- 🗑️ Delete notes
- 📄 Rename notes
- ⚡ Fast terminal interface
- 💾 Notes stored automatically in `~/.xnotes`

---

<p align="center">
  <img src="XNotes.png" width="600">
</p>

```
    ██╗  ██╗███╗   ██╗ ██████╗ ████████╗███████╗███████╗
    ╚██╗██╔╝████╗  ██║██╔═══██╗╚══██╔══╝██╔════╝██╔════╝
     ╚███╔╝ ██╔██╗ ██║██║   ██║   ██║   █████╗  ███████╗
     ██╔██╗ ██║╚██╗██║██║   ██║   ██║   ██╔══╝  ╚════██║
    ██╔╝ ██╗██║ ╚████║╚██████╔╝   ██║   ███████╗███████║
    ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝    ╚═╝   ╚══════╝╚══════╝ 
```

---

## Requirements

- Python 3.10+
- Pyperclip library installed
- xclip
- pygments library installed
- Prompt-toolkits library installed
- Nano
- Linux

---

## Installation
Download xclip library:
in Debian(and distros based of):
```bash
sudo apt-get install xclip
```
in Arch(and distros based of):
```bash
sudo pacman -S xclip   
```
in Fedora(and distros based of):
```bash
sudo dnf install xclip   
```
Download the requirement libraries:
```bash
pip install pyperclip pygements prompt-toolkit
```



Clone the repository:

```bash
git clone https://github.com/yourusername/XNotes.git
```

Enter the project:

```bash
cd XNotes
```

Run:

```bash
python3 xnotes.py
```

---

## Controls

| Key | Action |
|------|--------|
| ↑ ↓ | Navigate |
| Enter | Open note |
| D | Delete |
| R | Rename |
| Q | Quit |

---

## Notes Location

All notes are saved inside:

```text
~/.xnotes
```

Each note is stored as a Markdown (`.md`) file.

---

## Future Ideas

- Search notes
- Syntax highlighting
- Themes
- Multiple editors
- Note preview
- Tags
- Export to PDF

---

## License

GPL-3.0 License

---

Made with ❤️ from ABX.
