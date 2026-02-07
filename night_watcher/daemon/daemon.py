from base import Daemon


class MonitorDaemon(Daemon):

    def __init__(self, pid_file) -> None:
        super().__init__(pid_file)

    def run(self):
        pass