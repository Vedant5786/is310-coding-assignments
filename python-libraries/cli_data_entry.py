# cli_data_entry.py
# Command Line Data Curation homework
# This script lets someone enter records about college football players who
# moved to the NFL, so the college NIL value can be compared with the draft
# result and the rookie contract later. It saves the confirmed records to a CSV.

import csv
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()

# The CSV is saved next to this script so it is easy to find.
OUTPUT_FILE = Path(__file__).parent / "nil_to_nfl_data.csv"

FIELDS = [
    ("player", "Player name"),
    ("college", "College"),
    ("position", "Position (QB, WR, etc.)"),
    ("nil_value", "On3 NIL valuation in US dollars (numbers only, 0 if unknown)"),
    ("draft_result", "Draft result (round and pick, or Undrafted)"),
    ("rookie_contract", "Rookie contract total in US dollars (numbers only, 0 if unknown)"),
]

# Example data only. These rows show the format and are not real records.
EXAMPLE_DATA = [
    {"player": "Example Player A", "college": "Example State", "position": "QB",
     "nil_value": 2000000, "draft_result": "Round 1, Pick 5", "rookie_contract": 30000000},
    {"player": "Example Player B", "college": "Sample University", "position": "WR",
     "nil_value": 800000, "draft_result": "Round 3, Pick 80", "rookie_contract": 5000000},
]


def show_records(records, title):
    """Print a list of records as a Rich table."""
    table = Table(title=title)
    table.add_column("Player", style="bold cyan")
    table.add_column("College")
    table.add_column("Pos")
    table.add_column("NIL value", justify="right", style="green")
    table.add_column("Draft result")
    table.add_column("Rookie contract", justify="right", style="green")
    for r in records:
        table.add_row(
            r["player"], r["college"], r["position"],
            f"${int(r['nil_value']):,}", r["draft_result"], f"${int(r['rookie_contract']):,}",
        )
    console.print(table)


def ask_text(label):
    """Keep asking until the person types something."""
    while True:
        answer = console.input(f"[bold]{label}:[/bold] ").strip()
        if answer:
            return answer
        console.print("[red]This field cannot be empty. Try again.[/red]")


def ask_money(label):
    """Keep asking until the person types a whole number."""
    while True:
        answer = console.input(f"[bold]{label}:[/bold] ").strip().replace(",", "").replace("$", "")
        if answer.isdigit():
            return int(answer)
        console.print("[red]Please type numbers only, like 1500000.[/red]")


def get_one_record():
    """Ask for every field and return a dictionary."""
    record = {}
    for key, label in FIELDS:
        if key in ("nil_value", "rookie_contract"):
            record[key] = ask_money(label)
        else:
            record[key] = ask_text(label)
    return record


def save_records(records):
    """Write the confirmed records to the CSV file."""
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[key for key, _ in FIELDS])
        writer.writeheader()
        writer.writerows(records)
    console.print(f"[green]Saved {len(records)} record(s) to:[/green] {OUTPUT_FILE.resolve()}")


def main():
    console.print("[bold]College NIL to NFL Data Entry[/bold]\n")
    console.print("Here is what the data should look like (examples only, not saved):")
    show_records(EXAMPLE_DATA, "Example records")

    saved_records = []

    while True:
        console.print("\n[bold]Enter a new player.[/bold]")
        record = get_one_record()

        # Show the entry back and ask for confirmation before saving it.
        show_records([record], "You entered")
        confirm = console.input("Is this correct? (y/n): ").strip().lower()
        if confirm == "y":
            saved_records.append(record)
            console.print("[green]Entry kept.[/green]")
        else:
            console.print("[yellow]Entry thrown out. Let's enter it again.[/yellow]")
            continue

        again = console.input("Add another player? (y/n): ").strip().lower()
        if again != "y":
            break

    if saved_records:
        show_records(saved_records, "Records to save")
        save_records(saved_records)
    else:
        console.print("No confirmed records, so nothing was saved.")


if __name__ == "__main__":
    main()
