import typer
import psutil
from rich.console import Console
from rich.table import Table

console = Console()

app = typer.Typer()

@app.command("list")
def list_ports():
  display_ports(scan_ports())

@app.command()
def inspect(port: int):
  display_ports(scan_ports(port), port)

@app.command()
def free(port: int):
  pass

def scan_ports(port: int | None = None):
  seen = set()
  results = []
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

      seen.add((con.laddr.port, con.pid))

      results.append({
        "port": con.laddr.port,
        "pid": con.pid,
        "name": process_name
      })

  return results

def display_ports(results: list, port: int | None = None):
  table = Table(title="Listening TCP Ports")
  table.add_column("PORT", style="cyan")
  table.add_column("PID", style="magenta")
  table.add_column("Process", style="green")

  for row in results:
    table.add_row(
      str(row["port"]),
      str(row["pid"]),
      row["name"]
    )

  if table.row_count:
    console.print(table)
  elif port is not None:
    console.print(f"[yellow]No listening TCP connections found on port {port}.[/yellow]")
  else:
    console.print("[yellow]No listening TCP connections found.[/yellow]")

if __name__ == "__main__":
  app()