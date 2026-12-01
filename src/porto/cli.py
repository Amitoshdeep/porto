import re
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
def inspect(port: int = typer.Argument( ..., min = 1, max = 65535 )):
  display_ports(scan_ports(port), port)

@app.command()
def free(port: int =typer.Argument( ..., min = 1, max = 65535 )):
    results = scan_ports(port)

    if not results:
        console.print(f"[yellow]No listening TCP connections found on port {port}.[/yellow]")
        return

    display_ports(results, port)

    for row in results:
        pid = row["pid"]

        if pid is None or pid <= 4:
            console.print("[red]Invalid or protected PID.[/red]")
            continue

        try:
            process = psutil.Process(pid)
            name = process.name()

            # Conservative MVP: only allow common dev runtimes
            allowed = re.fullmatch(
                r"(python(?:3(?:\.\d+)?)?|node)(?:\.exe)?",
                name.lower()
            )

            if not allowed:
                console.print(f"[red]Refusing to terminate {name}.[/red]")
                continue

            if not typer.confirm(f"Terminate {name} (PID: {pid})?"):
                continue

            if not process.is_running() or not any(
                con.laddr.port == port
                and con.status == psutil.CONN_LISTEN
                for con in process.net_connections(kind="tcp")
            ):
                console.print("[yellow]Process or port ownership changed.[/yellow]")
                continue

            process.terminate()
            process.wait(timeout=3)

            console.print(f"[green]Terminated {name} successfully.[/green]")

        except psutil.NoSuchProcess:
            console.print("[yellow]Process no longer exists.[/yellow]")

        except psutil.AccessDenied:
            console.print("[red]Permission denied.[/red]")

        except psutil.TimeoutExpired:
            console.print("[yellow]Process did not exit in time.[/yellow]")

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