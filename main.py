import typer
import psutil
from rich.console import Console
from rich.table import Table

console = Console()

app = typer.Typer()

table = Table(title="Listening TCP Ports")

table.add_column("PORT", style="cyan")
table.add_column("PID", style="magenta")
table.add_column("Process", style="green")

@app.command("list")
def list_ports():
  scan_ports()

@app.command()
def inspect(port: int):
  scan_ports(port)

@app.command()
def free(port: int):
  pass

def scan_ports(port: int | None = None):
  seen = set()
  connections = psutil.net_connections(kind="tcp")
  for con in connections:
    if con.status == psutil.CONN_LISTEN:

      if port is not None and con.laddr.port != port:
        continue

      process_name = "Unknown"

      if (con.laddr.port, con.pid) in seen:
        continue

      if con.pid is not None:
        try:
            process_name = psutil.Process(con.pid).name()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

      seen.add( (con.laddr.port, con.pid) )
      table.add_row(str(con.laddr.port), str(con.pid), process_name)

  if table.row_count:
    console.print(table)
  elif port is not None:
    console.print(f"[yellow]No listening TCP connections found on port {port}.[/yellow]")
  else:
    console.print("[yellow]No listening TCP connections found.[/yellow]")

if __name__ == "__main__":
  app()