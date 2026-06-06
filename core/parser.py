import os
import re


def get_last_n_commands(n, log_file=os.path.expanduser("~/tcpy_session.log")):
    if not os.path.exists(log_file):
        return ["Error: Log file not found."]

    with open(log_file, "r") as f:
        content = f.read()

    # 1. Remove ANSI colors
    ansi_escape = re.compile(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")
    content = ansi_escape.sub("", content)

    # 2. Remove specific terminal "window title" junk (e.g., ]0;... or ]2;...)
    content = re.sub(r"\]\d;.*?\x07", "", content)

    # 3. Split into lines and remove empty ones
    lines = [line for line in content.splitlines() if line.strip() != ""]

    # 4. Filter out headers and technical noise
    final_lines = [
        line
        for line in lines
        if not line.startswith("Script")
        and not line.startswith("nvm:")
        and "EXIT_CODE" not in line
    ]

    return final_lines[-n:]
