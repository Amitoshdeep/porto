import psutil

connections = psutil.net_connections(kind="tcp")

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
    print(con.laddr.port, con.pid, process_name)