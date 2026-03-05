# Weather & Motivation CLI

A small Python CLI that fetches the current weather for any city and pairs it with a random motivational quote — right in your terminal.

## Features

- Current weather via [wttr.in](https://wttr.in)
- Random motivational quote from a curated list
- Coloured terminal output (ANSI — no extra dependencies)
- Clean `argparse` interface

## Quick Start

```bash
pip install -r requirements.txt

# Default city (Tel Aviv)
python main.py

# Specify a city
python main.py --city London
python main.py -c "New York"
```

## Requirements

- Python 3.10+
- `requests` (see `requirements.txt`)
