import typer
from night_watcher.daemon import monitor_daemon
from night_watcher.daemon.monitor_daemon import MonitorDaemon
from enum import Enum
from rich import print as rprint


def start(pid_file, log_file):

    monitor_daemon = MonitorDaemon(pid_file, log_file)

    monitor_daemon.start()

def stop(pid_file, log_file):

    monitor_daemon = MonitorDaemon(pid_file, log_file)

    monitor_daemon.stop()

def restart(pid_file, log_file):


    monitor_daemon = MonitorDaemon(pid_file, log_file)

    monitor_daemon.restart()


if __name__ == "__main__":
    typer.run(start)