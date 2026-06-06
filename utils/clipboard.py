import pyperclip
import subprocess
import sys


def copy_to_clipboard(text):
    """
    Copies the provided text to the system clipboard.
    Uses pyperclip as a primary handler, which supports:
    - macOS (pbcopy)
    - Linux (xclip or xsel)
    - Windows (clip.exe)
    """
    try:
        pyperclip.copy(text)
        return True
    except Exception as e:
        print(f"Error copying to clipboard: {e}")
        return False
