from rich.console import Console
from rich.rule import Rule


console = Console()

def start_mess() -> None:
    print()
    console.rule(
        "[italic yellow]Voice-Assistant[/italic yellow]",
        style="cyan",
    )

def ai_mess(content: str) -> None:
    console.print(f"[italic cyan]>>> {content}")

def user_mess(content: str) -> None:
    console.print(f"[italic yellow]>>> {content}")

def separate() -> None:
    console.rule(style="blue")

def record_mess() -> None:
    console.print(
        "[italic red]Type any key to start record...[/italic red]",
        end='',
    ) 

def recording_mess() -> None:
    console.print("[italic red]Recording...[/italic red]", end='') 

def end_mess() -> None:
    print()
    console.print("\n[italic red]Ended...[/italic red]", end='\n')

def empty_mess() -> None:
    console.print("\n[bold red]Empty record, check your microphone.[/]")
