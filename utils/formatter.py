import json
from rich.console import Console
from rich.table import Table
from rich import box

console = Console()


def _minutes_to_hm(minutes: int) -> str:
    if not minutes:
        return "N/A"
    h, m = divmod(int(minutes), 60)
    return f"{h}h {m:02d}m"


def _stops_label(stops: int) -> str:
    if stops == 0:
        return "[green]Nonstop[/green]"
    return f"[yellow]{stops} stop{'s' if stops > 1 else ''}[/yellow]"


def format_results(data) -> None:
    if isinstance(data, str):
        try:
            flights = json.loads(data)
        except json.JSONDecodeError:
            console.print(f"\n[bold red]Could not parse flight results:[/bold red] {data}")
            return
    else:
        flights = data

    if not flights or not isinstance(flights, list):
        console.print("\n[bold yellow]No flight results to display.[/bold yellow]")
        return

    table = Table(
        title="Top Flight Results",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan",
        show_lines=True,
    )

    table.add_column("Rank", justify="center", style="bold white", width=6)
    table.add_column("Airline", style="bold blue", min_width=18)
    table.add_column("Price (USD)", justify="right", style="bold green", min_width=12)
    table.add_column("Stops", justify="center", min_width=10)
    table.add_column("Duration", justify="center", min_width=10)
    table.add_column("Departs", justify="center", min_width=10)
    table.add_column("Arrives", justify="center", min_width=10)

    for rank, flight in enumerate(flights, start=1):
        price = flight.get("price", 0)
        price_str = f"${price:,.0f}" if price else "N/A"
        duration_str = _minutes_to_hm(flight.get("duration", 0))
        stops_str = _stops_label(flight.get("stops", 0))

        table.add_row(
            str(rank),
            flight.get("airline", "Unknown"),
            price_str,
            stops_str,
            duration_str,
            flight.get("departure_time", "N/A"),
            flight.get("arrival_time", "N/A"),
        )

    console.print()
    console.print(table)
    console.print(
        "\n[dim]To book: [link=https://www.google.com/flights]google.com/flights[/link] "
        "or visit the airline website directly.[/dim]\n"
    )
