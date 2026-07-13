# TypingTailor

**TypingTailor** is a TUI typing practice application written in Python. 

Features:
- Typing practice modes (all modes provide a list of words for the user to type): 
    - Type as fast as you can for 15/30/60 seconds
    - Type 50/100 words as fast as you can
    - Zen mode: no limit
- Statistics screen where user can see stats from their last run
- Logging of statistics from all runs
- Support for QWERTY, Colemak, and Dvorak keyboard layouts, as well as any custom user
  defined layout
- Learning mode where one letter is introduced at a time

## Development

### Setup
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
```

### Run
```bash
python -m typingtailor.main
```

The app launches in full-screen Textual mode. Use the keyboard to interact, and press `Esc` or `Ctrl+C` to quit.

### Test and Quality Checks
```bash
pytest
ruff check .
mypy typingtailor
```
