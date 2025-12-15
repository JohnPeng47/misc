# misc-claude

Small collection of experimental scripts. Each file is meant to be self-contained, so keep this document updated as the project grows.

## File Index
| File | Description |
|------|-------------|
| [audio.py](audio.py) | Terminal-based bilingual dialogue prompter; prints Japanese/Romaji/English lines with color-coded cues and a second-by-second countdown synced to the 0:35–1:22 portion of an external recording. |

> When a new file is added, create another row using `[relative/path](relative/path)` plus a short description so this table stays the single source of truth.

## Usage
```bash
python3 audio.py
```
The script waits for Enter, shows the next line for each speaker, and renders a progress bar for the allotted duration so you can rehearse in sync with the referenced audio track.

## Adding More Files
- Give each script a short descriptive docstring or top-of-file comment.
- Update the **File Index** table right away; keep rows alphabetized once multiple files exist.
- If a file needs setup steps, add a short subsection below this one so future contributors can find it quickly.
