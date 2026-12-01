import psutil
from rich.console import Console
from rich.table import Table

connections = psutil.net_connections(kind="tcp")

seen = set()
console = Console()
table = Table(title="Listening TCP Ports")

table.add_column("PORT", style="cyan")
table.add_column("PID", style="magenta")
table.add_column("Process", style="green")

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
    # print(con.laddr.port, con.pid, process_name)

console.print(table)