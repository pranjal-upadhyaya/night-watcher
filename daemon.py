import os
import sys

print(f"PID before fork: {os.getpid()}")

pid = os.fork()

if pid > 0:
    print(f"I'm the parent and my PID is: {os.getpid()}")
    print(f"I'm the parent and my child PID is: {pid}")
    sys.exit(0)
else:
    print(f"I'm the child and my PID is: {os.getpid()}")
    print(f"I'm the child and my parent PID is: {os.getppid()}")
    sys.exit(0)