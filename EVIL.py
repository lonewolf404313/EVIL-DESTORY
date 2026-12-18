import os
import sys
import time
import math
import random
import shutil
import re
from urllib.parse import urlsplit

RED = "\033[1;31m"
GREEN = "\033[38;2;34;221;119m"
NAVY = "\033[38;2;65;105;225m"
BLOOD = "\033[38;2;227;38;54m"
WHITE = "\033[1;97m"
GREY = "\033[90m"
RESET = "\033[0m"

DELAY = 0.25
LOG_COUNT = 80

BROWSERS = [
    "Chrome", "Firefox", "Lite", "Lite 1",
    "Lite 2", "Opera", "Edge", "Brave",
    "Safari", "Chromium", "DuckDuckGo"
]

REPORTS = [
    "SPAM / FRAUD",
    "FAKE ACCOUNT",
    "SEXUAL EXPLOITATION",
    "IMPERSONATION",
    "HARASSMENT",
    "SCAM / FRAUD",
    "MISLEADING CONTENT",
    "COPYRIGHT",
    "FAKE IDENTITY",
    "UNWANTED CONTENT"
]

CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"


def random_id(n=9):
    return "".join(random.choices(CHARS, k=n))


# ============== STARTUP PATCH ==============


def startup_check():
    os.system("clear")

    print(RED + "╔══════════════════════════════════════╗")
    print("║          REPT EVIL EYE               ║")
    print("║          URL VERIFICATION            ║")
    print("╚══════════════════════════════════════╝" + RESET)

    print()
    url = input(WHITE + " ENTER URL: " + RESET).strip()

    print()

    try:
        parsed = urlsplit(url)

        valid = (
            parsed.scheme in ("http", "https")
            and bool(parsed.hostname)
            and bool(re.fullmatch(
                r"[A-Za-z0-9.-]+",
                parsed.hostname
            ))
            and "." in parsed.hostname
            and not parsed.hostname.startswith(".")
            and not parsed.hostname.endswith(".")
            and not any(
                part == "" for part in parsed.hostname.split(".")
            )
            and len(parsed.hostname) <= 253
            and (parsed.port is None or 1 <= parsed.port <= 65535)
            and not any(ch.isspace() for ch in url)
        )

    except ValueError:
        valid = False

    if not valid:
        print(RED + "[ INVALID URL ]" + RESET)
        return False

    print(GREEN + "[ URL SYNTAX VALID ]" + RESET)
    print(GREEN + "[ STARTING RDCS... ]" + RESET)
    time.sleep(0.7)

    return True


# ============== EVIL EYE ==============

def eye_art(width, height):
    output = []

    for py in range(height):
        line = ""

        for px in range(width):
            x = (px - width / 2) / (width * 0.352)
            y = (py - height / 2) / (height / 1.16)

            ax = abs(x)
            ay = abs(y)

            edge = (
                0.53 * (1 - (ax / 1.32)**1.65)
                if ax < 1.32 else 0
            )

            if ay > edge or edge <= 0:
                line += " "
                continue

            r = math.sqrt(x*x + (y*1.8)**2)
            angle = math.atan2(y*1.8, x)

            color = (105, 15, 22)

            if r < 0.44:
                color = (130, 0, 12)
                ray = abs(math.sin(angle * 19 + r * 25))

                if ray > 0.73:
                    color = (255, 20, 30)
                elif ray > 0.45:
                    color = (190, 0, 18)

            if 0.30 < r < 0.34:
                color = (255, 35, 35)

            if r < 0.145:
                color = (3, 0, 5)

            if abs(x) < 0.025 and abs(y) < 0.19:
                color = (0, 0, 0)

            if abs(ay - edge) < 0.035:
                color = (255, 25, 35)

            if ((x + 0.20)**2 + (y + 0.13)**2) < 0.002:
                color = (255, 210, 210)

            rr, gg, bb = color
            line += f"\033[38;2;{rr};{gg};{bb}m█"

        output.append(line + RESET)

    return output


# ============== TERMINAL LAYOUT ==============

def build_layout():
    size = shutil.get_terminal_size((100, 45))

    width = size.columns
    height = size.lines

    eye_width = min(88, max(20, width - 2))
    eye_height = min(29, max(11, height - 20))

    rows = max(5, min(14, height - eye_height - 9))

    col1 = width // 3
    col2 = width // 3
    col3 = width - col1 - col2

    eye = eye_art(eye_width, eye_height)

    lines = []

    for item in eye:
        lines.append(item.center(width + 30))

    lines.append("")
    lines.append(
        RED + "◈  R D C S  //  E V I L  E Y E  ◈".center(width) + RESET
    )
    lines.append(RED + "═" * width + RESET)

    lines.append(
        WHITE + " PREMIUM POWER ENGINE".ljust(width) + RESET
    )

    lines.append(
        GREY + " MODE : ONLINE / LOCAL EVENTS".ljust(width) + RESET
    )

    lines.append(RED + "═" * width + RESET)

    headers = (
        GREEN + "PASS TRY".center(col1) + RESET +
        NAVY + "BROWSER STREAM".center(col2) + RESET +
        BLOOD + "REPORT CATEGORIES".center(col3) + RESET
    )

    lines.append(headers)
    lines.append(DARK_LINE(width))

    return lines, rows, width, (col1, col2, col3)


def DARK_LINE(width):
    return GREY + "─" * width + RESET


# ============== DATA ==============

def new_entries(serial):
    return [
        f"{serial:05d}  {random_id(9)}",
        f"{serial:05d}  {random.choice(BROWSERS)}",
        f"{serial:05d}  {random.choice(REPORTS)}"
    ]


# ============== RENDER ENGINE ==============

def main():
    layout, rows, width, sizes = build_layout()

    columns = [[], [], []]

    total = 0
    cycle = 1

    col1, col2, col3 = sizes
    colors = [GREEN, NAVY, BLOOD]

    log_start = len(layout) + 1
    footer = log_start + rows

    try:
        sys.stdout.write("\033[?1049h")
        sys.stdout.write("\033[?25l")
        sys.stdout.write("\033[2J\033[H")

        for line in layout:
            sys.stdout.write(line + "\n")

        for _ in range(rows):
            sys.stdout.write(" " * width + "\n")

        sys.stdout.write("\n")
        sys.stdout.flush()

        while True:
            total += 1
            cycle = ((total - 1) // LOG_COUNT) + 1

            entries = new_entries(total)

            for i in range(3):
                columns[i].insert(0, entries[i])
                columns[i] = columns[i][:rows]

            for row in range(rows):
                position = log_start + row

                sys.stdout.write(f"\033[{position};1H")

                for col in range(3):
                    value = (
                        columns[col][row]
                        if row < len(columns[col])
                        else ""
                    )

                    segment = sizes[col]

                    if col == 2:
                        segment = width - col1 - col2

                    value = value[:segment].ljust(segment)

                    sys.stdout.write(colors[col] + value + RESET)

            status = (
                f" ENGINE: RUNNING | CYCLE: {cycle}"
                f" | TOTAL: {total} | RUNTIME: UNLIMITED"
            )

            sys.stdout.write(
                f"\033[{footer};1H"
                + RED + status[:width].ljust(width) + RESET
            )

            sys.stdout.flush()
            time.sleep(DELAY)

    except KeyboardInterrupt:
        pass

    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.write("\033[?1049l")
        sys.stdout.write(RED + "\n[ RDCS ] STOPPED\n" + RESET)
        sys.stdout.flush()


if __name__ == "__main__":
    if startup_check():
        main()
