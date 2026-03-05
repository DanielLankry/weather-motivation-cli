#!/usr/bin/env python3
"""
Weather & Motivation CLI — fetch current weather and a motivational quote.

Usage:
    python main.py                  # defaults to Tel Aviv
    python main.py --city London
    python main.py -c "New York"
"""

import argparse
import random
import sys

import requests

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

QUOTES = [
    "The only way to do great work is to love what you do. — Steve Jobs",
    "It does not matter how slowly you go as long as you do not stop. — Confucius",
    "Believe you can and you're halfway there. — Theodore Roosevelt",
    "Act as if what you do makes a difference. It does. — William James",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. — Winston Churchill",
    "What lies behind us and what lies before us are tiny matters compared to what lies within us. — Ralph Waldo Emerson",
    "The best time to plant a tree was 20 years ago. The second best time is now. — Chinese Proverb",
    "Your limitation—it's only your imagination.",
    "Dream it. Wish it. Do it.",
    "Great things never come from comfort zones.",
]

# ANSI colour helpers (no external dependency needed)
BOLD = "\033[1m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
DIM = "\033[2m"
RESET = "\033[0m"


# ---------------------------------------------------------------------------
# Core functions
# ---------------------------------------------------------------------------


def fetch_weather(city: str) -> str:
    """Fetch a short weather summary from wttr.in for the given city."""
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text.strip()


def random_quote() -> str:
    """Return a random motivational quote."""
    return random.choice(QUOTES)


def print_banner() -> None:
    """Print a decorative banner."""
    line = f"{CYAN}{'=' * 50}{RESET}"
    print(line)
    print(f"{BOLD}{CYAN}  Weather & Motivation CLI{RESET}")
    print(line)


def print_weather(city: str) -> None:
    """Fetch and display weather for *city*."""
    print(f"\n{YELLOW}{BOLD}Weather{RESET}")
    try:
        weather = fetch_weather(city)
        print(f"  {GREEN}{weather}{RESET}")
    except requests.RequestException as exc:
        print(f"  {RED}Could not fetch weather: {exc}{RESET}")


def print_quote() -> None:
    """Display a random motivational quote."""
    quote = random_quote()
    print(f"\n{YELLOW}{BOLD}Quote of the Moment{RESET}")
    print(f"  {DIM}\"{quote}\"{RESET}")


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Fetch current weather and a motivational quote.",
    )
    parser.add_argument(
        "-c",
        "--city",
        default="Tel Aviv",
        help="City to fetch weather for (default: Tel Aviv)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    print_banner()
    print_weather(args.city)
    print_quote()
    print()


if __name__ == "__main__":
    main()
