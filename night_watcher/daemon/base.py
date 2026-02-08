from shutil import ExecError
import os, sys, time, atexit, signal

class Daemon:

    def __init__(self, pid_file, log_file) -> None:
        self.pid_file = pid_file
        self.log_file = log_file

    def daemonize(self):
        
        """
        Daemonize class. UNIX double fork mechanism
        """

        """
        Duplicate the current process and kill the parent
        """
        try:
            pid = os.fork()
            if pid > 0:
                sys.stdout.write(f"""
                    exiting first parent process
                """)
                sys.exit(0)
        except OSError as err:
            sys.stderr.write(f"""
                fork #1 failed: {err}
            """)
            sys.exit(1)

        """
        Decouple the child process from the parent environment through the following steps:
            1. Set the current working directory as root.
            2. Create a new session and set the child process as its master.
            3. Enable all file permissions for the child process.
        """

        os.chdir("/")
        os.setsid()
        os.umask(0)

        """
        Duplicate the child process and kill the elder child
        """
        try:
            pid = os.fork()
            if pid > 0:
                sys.stdout.write(f"""
                    exiting second parent process
                """)
                sys.exit(0)
        except OSError as err:
            sys.stderr.write(f"""
                fork #2 failed: {err}
            """)
            sys.exit(1)

        """
        Redirect standard file descriptors
        """
        sys.stdout.flush()
        sys.stderr.flush()

        si = open(os.devnull, 'r')
        so = open(self.log_file, 'a+')
        se = open(self.log_file, 'a+')

        os.dup2(si.fileno(), sys.stdin.fileno())
        os.dup2(so.fileno(), sys.stdout.fileno())
        os.dup2(se.fileno(), sys.stderr.fileno())

        """
        Delete pid on exit
        """
        atexit.register(self.delpid)

        """
        Write pid on start
        """
        sys.stdout.write("writing pid file\n")
        pid = str(os.getpid())
        with open(self.pid_file, 'w+') as f:
            f.write(pid + '\n')

    def delpid(self):
        """
        Delete pid file
        """
        os.remove(self.pid_file)

    def start(self):
        """
        Start the daemon
        """

        try:
            with open(self.pid_file, 'r') as f:
                pid = int(f.read().strip())
        except OSError:
            pid = None

        if pid:
            message = f"pidfile {self.pid_file} already exists.\nDaemon already running.\n"
            sys.stderr.write(message)
            sys.exit(1)

        self.daemonize()
        try:
            self.run()
        except ExecError as err:
            message = f"Failed to start daemon runner: {err}"
            sys.exit(1)

    def stop(self):
        """
        Stop the daemon
        """

        try:
            with open(self.pid_file, 'r') as f:
                pid = int(f.read().strip())
        except OSError:
            pid = None

        if not pid:
            message = f"pidfile {self.pid_file} does not exist.\nDaemon not running."
            sys.stderr.write(message)
            sys.exit(1)

        try:
            while True:
                os.kill(pid, signal.SIGTERM)
                time.sleep(0.1)
        except OSError as err:
            e = str(err.args)
            if e.find("No such process") > 0:
                if os.path.exists(self.pid_file):
                    os.remove(self.pid_file)
            else:
                print(e)
                sys.exit(1)


    def restart(self):
        """
        Restart the daemon
        """
        self.stop()
        self.start()


    def check_status(self):
        """
        Check the current status of the daemon
        """

        try:
            with open(self.pid_file, 'r') as f:
                pid = int(f.read().strip())
        except OSError:
            pid = None

        if pid:
            return 1
        else:
            return 0

    def get_daemon_pid(self):
        """
        Get the process id of the daemon
        """

        try:
            with open(self.pid_file, 'r') as f:
                pid = int(f.read().strip())
        except OSError:
            pid = None

        return pid



    def run(self):
        pass