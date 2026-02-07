from typer import Typer
from daemon import MonitorDaemon
from enum import Enum

app = Typer(
    name = "Monitor Daemon"
)

arg_map = {
    "daemon": None
}

class CommandObject(str, Enum):
    daemon = "daemon"

@app.command
def initialize(pid_file):
    monitor_daemon = MonitorDaemon(pid_file)
    arg_map["daemon"] = monitor_daemon
    return None

@app.command
def start(arg: CommandObject):

    mapped_arg = arg_map[arg.value]

    if mapped_arg is None:
        print(f"[italic red] Daemon not initialized [/italic red]")
        return

    mapped_arg.start()

@app.command
def stop(arg: CommandObject):
    mapped_arg = arg_map[arg.value]

    if mapped_arg is None:
        print(f"[italic red] No existing daemon to stop [/italic red]")
        return

    mapped_arg.start()

@app.command
def restart(arg: CommandObject):
    mapped_arg = arg_map[arg.value]

    if mapped_arg is None:
        print(f"[italic red] No existing daemon to restart [/italic red]")
        return

    mapped_arg.restart()