import os
import typer
import subprocess
import time
from night_watcher.daemon import monitor_daemon
from night_watcher.daemon.monitor_daemon import MonitorDaemon
from enum import Enum
from rich import print as rprint

def check_status():

    monitor_daemon = MonitorDaemon()
    daemon_status = monitor_daemon.check_status()

    if daemon_status == 1:
        return "Running Daemon found."
    else:
        return "No running Daemon found."

def get_daemon_pid():

    monitor_daemon = MonitorDaemon()
    pid = monitor_daemon.get_daemon_pid()

    if pid:
        return str(pid)
    return "No running Daemon found."

def start_daemon():

    pid = os.fork()

    if pid > 0:
        os.waitpid(pid, 0)
    else:
        monitor_daemon = MonitorDaemon()
        monitor_daemon.start()

    monitor_daemon = MonitorDaemon()
    daemon_status = monitor_daemon.check_status()

    if daemon_status == 1:
        return "Daemon started successfully."
    else:
        return "Daemon startup failed."


def stop_daemon():

    pid = os.fork()

    if pid > 0:
        os.waitpid(pid, 0)
    else:
        monitor_daemon = MonitorDaemon()
        monitor_daemon.stop()

    monitor_daemon = MonitorDaemon()
    daemon_status = monitor_daemon.check_status()

    retries = 3
    while daemon_status != 0 and retries > 0:
        daemon_status = monitor_daemon.check_status()
        retries -= 1

    if daemon_status == 0:
        return "Daemon stopped successfully."
    else:
        return "Daemon closure failed."

def restart_daemon():

    monitor_daemon = MonitorDaemon()
    daemon_status = monitor_daemon.check_status()

    if daemon_status == 0:
        return "No running daemon found."

    pid = os.fork()

    if pid > 0:
        os.waitpid(pid, 0)
    else:
        monitor_daemon = MonitorDaemon()
        monitor_daemon.restart()

    time.sleep(0.1)

    monitor_daemon = MonitorDaemon()
    daemon_status = monitor_daemon.check_status()

    if daemon_status == 1:
        return "Daemon restarted successfully."
    else:
        return "Daemon restart failed."

valid_command_dict = {
    "start daemon": start_daemon,
    "stop daemon": stop_daemon,
    "restart daemon": restart_daemon,
    "check status": check_status,
    "get daemon pid": get_daemon_pid
}


if __name__ == "__main__":
    while 1:
        input_command = input(f"cmd> ")
        if input_command in valid_command_dict:
            cmd = valid_command_dict[input_command]
            result = cmd()
            print(f"cmd> {result}")
        else:
            print(f"cmd> invalid command {input_command}")