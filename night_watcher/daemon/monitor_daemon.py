from night_watcher.daemon.base import Daemon
import time
import sys


class MonitorDaemon(Daemon):

    def __init__(self, pid_file, log_file) -> None:
        super().__init__(pid_file, log_file)

    def run(self):
        log_file = "/tmp/night-watcher.log"
        while True:
            sys.stdout.write("ping\n")
            with open(log_file, 'a+') as f:
                f.write("testing daemon" + "\n")
            time.sleep(2)

if __name__ == "__main__":
    pid_file = "/tmp/night-watcher.pid"
    log_file = "/tmp/night-watcher-daemon.log"

    monitor_daemon = MonitorDaemon(pid_file, log_file)

    monitor_daemon.stop()