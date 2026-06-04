import sys
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from .runner import run_command, extract_error_query
from .stackoverflow import fetch_top_answer

def main():
    console = Console()
    
    if len(sys.argv) < 2:
        console.print("[bold red]Usage:[/] sleuth <command> [args...]")
        sys.exit(1)
        
    command = sys.argv[1:]
    console.print(f"[bold cyan]🕵️  Sleuth is watching:[/] {' '.join(command)}")
    
    exit_code, stderr = run_command(command)
    
    if exit_code == 0:
        sys.exit(0)
        
    console.print(f"\n[bold red]Command failed with exit code {exit_code}[/]")
    console.print(stderr, style="red")
    
    query = extract_error_query(stderr)
    if not query:
        sys.exit(exit_code)
        
    with console.status(f"[bold yellow]Searching StackOverflow for '{query}'...[/]"):
        solution = fetch_top_answer(query)
        
    if solution:
        console.print(Panel(Markdown(solution), title="[bold green]Top StackOverflow Solution[/]", border_style="green"))
    else:
        console.print("[dim yellow]No relevant StackOverflow solutions found.[/]")
        
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
