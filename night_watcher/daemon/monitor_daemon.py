from night_watcher.daemon.base import Daemon
import time


class MonitorDaemon(Daemon):

    def __init__(self, pid_file) -> None:
        super().__init__(pid_file)

    def run(self):
        log_file = "/tmp/night-watcher.log"
        while True:
            with open(log_file, 'a+') as f:
                f.write("testing daemon" + "/n")
            time.sleep(2)

if __name__ == "__main__":
    pid_file = "/tmp/night-watcher.pid"

    monitor_daemon = MonitorDaemon(pid_file)

    monitor_daemon.stop()