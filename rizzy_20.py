import os
import random
import sys
import time
from PIL import Image, ImageEnhance

# Cyberpunk Neon ANSI Colors
NEON_GREEN = "\033[92m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM_GREEN = "\033[32m"
BOLD = "\033[1m"
RESET = "\033[0m"

BLOCKS = [" ", "░", "▒", "▓", "█"]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def type_out(text, delay=0.03, color=NEON_GREEN):
    sys.stdout.write(color)
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(RESET + "\n")

def matrix_rain(duration=2.2, width=72):
    chars = "0123456789ABCDEF@#$%&*<>[]{}RIZZY20LAW"
    end_time = time.time() + duration
    while time.time() < end_time:
        line = ""
        for _ in range(width):
            if random.random() < 0.28:
                tone = NEON_GREEN if random.random() < 0.7 else DIM_GREEN
                line += f"{tone}{random.choice(chars)}{RESET}"
            else:
                line += " "
        print(line)
        time.sleep(0.05)

def hack_bar(task):
    print(f"{CYAN}[SYSTEM] {task}{RESET}")
    for i in range(26):
        pct = i * 4
        bar = "█" * i + "░" * (25 - i)
        sys.stdout.write(f"\r{NEON_GREEN}[{bar}] {pct}%{RESET}")
        sys.stdout.flush()
        time.sleep(0.04)
    print("\n")

def find_photo(base_name):
    for ext in [".jpg", ".jpeg", ".jpg.jpeg", ".png"]:
        if os.path.exists(base_name + ext):
            return base_name + ext
    return None

def render_cyber_ascii(image_path, width=68, mode="cyber_green"):
    img = Image.open(image_path).convert("RGB")
    orig_w, orig_h = img.size
    aspect_ratio = orig_h / orig_w
    new_height = int(width * aspect_ratio * 0.52)
    img = img.resize((width, new_height))
    img = ImageEnhance.Contrast(img).enhance(1.4)

    lines = []
    for y in range(new_height):
        line = ""
        for x in range(width):
            r, g, b = img.getpixel((x, y))
            brightness = int(0.299 * r + 0.587 * g + 0.114 * b)
            char = BLOCKS[min(brightness * len(BLOCKS) // 256, len(BLOCKS) - 1)]

            if mode == "cyber_green":
                # Retro green-tinted hacker phosphor look for High School archive
                gr = int(brightness * 0.15)
                gg = min(255, int(brightness * 1.15))
                gb = int(brightness * 0.35)
                line += f"\033[38;2;{gr};{gg};{gb}m{char}\033[0m"
            else:
                # Full TrueColor enhanced for University Law era
                line += f"\033[38;2;{r};{g};{b}m{char}\033[0m"
        lines.append(line)
    return "\n".join(lines)

def glitch_flash():
    glitches = [
        f"{RED}>> WARNING: TIMELINE SHIFT DETECTED <<{RESET}",
        f"{CYAN}>> UPGRADING DOSSIER: HIGH SCHOOL -> LAW SCHOOL <<{RESET}",
        f"{MAGENTA}>> LOADING LEVEL 20 COUNSELOR PROFILE... <<{RESET}",
    ]
    for msg in glitches:
        print(msg)
        time.sleep(0.35)
    print()

def main():
    clear()
    matrix_rain(2.0)
    clear()

    type_out(">> INITIALIZING SECURE BREACH // TARGET: DEC 19...", 0.03, CYAN)
    time.sleep(0.4)

    # Security Question 1: Target Codename
    target = input(f"{YELLOW}>> ENTER TARGET CODENAME: {RESET}").strip()
    if "rizzy" not in target.lower():
        type_out("[X] CODENAME MISMATCH — OVERRIDING FOR SUBJECT: RIZZY...", 0.03, RED)
    else:
        type_out("[✓] TARGET CONFIRMED: RIZZY.", 0.03, NEON_GREEN)

    # Security Question 2: Backleft Crew Check
    squad = input(f"{CYAN}>> SECURITY CLEARANCE — NAME THE HIGH SCHOOL SQUAD: {RESET}").strip()
    if "backleft" in squad.lower().replace(" ", ""):
        type_out("[✓] ACCESS GRANTED. DAY-ONE BACKLEFT BROTHERHOOD VERIFIED!", 0.03, NEON_GREEN)
    else:
        type_out("[!] CLOSE ENOUGH — BACKLEFT PROTOCOL UNLOCKED ANYWAY.", 0.03, YELLOW)

    time.sleep(0.8)
    clear()
    hack_bar("DECRYPTING ARCHIVE 01: HIGH SCHOOL ORIGINS...")

    hs_photo = find_photo("rizzy_hs")
    if hs_photo:
        print(f"{BOLD}{NEON_GREEN}[ARCHIVE 01 // HIGH SCHOOL ERA — BACKLEFT ROOTS]{RESET}")
        for row in render_cyber_ascii(hs_photo, width=68, mode="cyber_green").splitlines():
            print(row)
            time.sleep(0.02)
    else:
        print(f"{YELLOW}[!] Save high school photo as 'rizzy_hs.jpg' to display Archive 01.{RESET}")

    print()
    input(f"{MAGENTA}>> PRESS [ENTER] TO INITIATE TIMELINE EVOLUTION (LEVEL 20)...{RESET}")

    clear()
    glitch_flash()
    hack_bar("COMPILING PRESENT-DAY FILE: UNIVERSITY LAW STUDENT...")

    law_photo = find_photo("rizzy_law")
    if law_photo:
        print(f"{BOLD}{CYAN}[FILE 02 // PRESENT ERA — FUTURE ADVOCATE OF THE HIGH COURT]{RESET}")
        for row in render_cyber_ascii(law_photo, width=68, mode="truecolor").splitlines():
            print(row)
            time.sleep(0.02)
    else:
        print(f"{YELLOW}[!] Save university law photo as 'rizzy_law.jpg' to display File 02.{RESET}")

    banner_20 = f"""{BOLD}{CYAN}
     ██████╗  ██████╗ 
     ╚════██╗██╔═████╗
      █████╔╝██║██╔██║
     ██╔═══╝ ████╔╝██║
     ███████╗╚██████╔╝
     ╚══════╝ ╚═════╝ {RESET}"""

    print(banner_20)
    print(f"{BOLD}{NEON_GREEN}================ [ CLASSIFIED DOSSIER: RIZZY ] ================ {RESET}")
    print(f"{CYAN}  STATUS       :{RESET} {BOLD}LEVEL 20 UNLOCKED (DEC 19){RESET}")
    print(f"{CYAN}  ORIGIN SQUAD :{RESET} {NEON_GREEN}BACKLEFT — UNBREAKABLE BROTHERHOOD{RESET}")
    print(f"{CYAN}  CAREER PATH  :{RESET} {YELLOW}ELITE LAWYER IN THE MAKING ⚖️{RESET}")
    print(f"{BOLD}{NEON_GREEN}=============================================================== {RESET}\n")

    type_out("Happy 20th Birthday, Rizzy!", 0.04, BOLD + YELLOW)
    type_out("From holding it down in the Backleft trenches in high school to", 0.03, NEON_GREEN)
    type_out("conquering law school today — watching your journey is elite.", 0.03, NEON_GREEN)
    type_out("Keep winning every case, every room, and every chapter ahead.", 0.03, CYAN)
    type_out("Here's to becoming the best lawyer out there! ⚖️🥂🔥", 0.04, BOLD + MAGENTA)
    print()

if __name__ == "__main__":
    main()
