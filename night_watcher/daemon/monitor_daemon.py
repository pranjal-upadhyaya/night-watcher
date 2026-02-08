from night_watcher.daemon.base import Daemon
from night_watcher.config.daemon_config import monitor_daemon_config
import time
import sys


class MonitorDaemon(Daemon):

    def __init__(self) -> None:
        pid_file = monitor_daemon_config.pid_file
        log_file = monitor_daemon_config.log_file
        super().__init__(pid_file, log_file)

    def run(self):
        log_file = "/tmp/night-watcher.log"
        while True:
            sys.stdout.write("ping\n")
            with open(log_file, 'a+') as f:
                f.write("testing daemon" + "\n")
            time.sleep(2)

if __name__ == "__main__":

    monitor_daemon = MonitorDaemon()

    monitor_daemon.stop()