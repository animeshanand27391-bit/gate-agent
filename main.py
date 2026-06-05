import os
import sys
import json

from dotenv import load_dotenv
from rich.console import Console
from rich.prompt import Prompt

load_dotenv()

console = Console()


def _check_env() -> bool:
    missing = []
    if not os.getenv("ANTHROPIC_API_KEY"):
        missing.append("ANTHROPIC_API_KEY")
    if not os.getenv("SERPAPI_API_KEY"):
        missing.append("SERPAPI_API_KEY")
    if missing:
        console.print(
            f"[bold red]Error:[/bold red] Missing environment variable(s): {', '.join(missing)}\n"
            "Please add them to your .env file and restart."
        )
        return False
    return True


def _extract_flights_from_response(response: str) -> list[dict] | None:
    """Try to parse a JSON flight list from the agent's text response."""
    start = response.find("[")
    end = response.rfind("]")
    if start != -1 and end != -1 and end > start:
        try:
            return json.loads(response[start : end + 1])
        except json.JSONDecodeError:
            pass
    return None


def main() -> None:
    if not _check_env():
        sys.exit(1)

    from agent.flight_agent import run_agent
    from utils.formatter import format_results

    console.print(
        "\n[bold cyan]Flight Search AI Agent[/bold cyan] — powered by Claude & SerpApi\n"
        "Type [bold]exit[/bold] or [bold]quit[/bold] to stop.\n"
    )

    while True:
        query = Prompt.ask(
            "[bold yellow]Enter your flight query[/bold yellow]\n"
            "  One way:    cheapest flight from SEA to AMS on 2026-06-30\n"
            "  Round trip: round trip from SEA to AMS on 2026-06-30 returning 2026-07-15"
        ).strip()

        if not query:
            continue
        if query.lower() in {"exit", "quit"}:
            console.print("\n[bold cyan]Goodbye![/bold cyan]")
            break

        console.print("\n[dim]Searching...[/dim]\n")

        try:
            response = run_agent(query)
        except Exception as e:
            console.print(f"\n[bold red]Agent error:[/bold red] {e}\n")
            continue

        flights = _extract_flights_from_response(response)
        if flights:
            format_results(flights)
        else:
            console.print(f"\n[bold white]Agent response:[/bold white]\n{response}\n")


if __name__ == "__main__":
    main()
