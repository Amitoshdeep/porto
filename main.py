import typer
import psutil
from rich.console import Console
from rich.table import Table

connections = psutil.net_connections(kind="tcp")

console = Console()

app = typer.Typer()

table = Table(title="Listening TCP Ports")

table.add_column("PORT", style="cyan")
table.add_column("PID", style="magenta")
table.add_column("Process", style="green")

@app.command("list")
def list_ports():
  seen = set()
  for con in connections:
    if con.status == psutil.CONN_LISTEN:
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
  console.print(table)


@app.command()
def inspect(port: int):
  seen = set()
  for con in connections:
    if con.status == psutil.CONN_LISTEN and con.laddr.port == port:
      process_name = "Unknown"

      if ( con.laddr.port, con.pid ) in seen:
        continue

      if con.pid is not None:
        try:
          process_name = psutil.Process(con.pid).name()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
          pass

      seen.add( (con.laddr.port, con.pid ) )
      table.add_row(str(con.laddr.port), str(con.pid), process_name)
  console.print(table)

@app.command()
def free(port: int):
  pass

if __name__ == "__main__":
  app()