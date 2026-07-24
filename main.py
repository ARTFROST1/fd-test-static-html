"""Minimal FrostDeploy python worker: heartbeat loop (simulates a Telegram bot)."""
import signal
import sys
import time

import six  # proves pip install from requirements.txt ran

running = True


def stop(signum, frame):
    global running
    print(f"received signal {signum}, shutting down", flush=True)
    running = False


signal.signal(signal.SIGTERM, stop)
signal.signal(signal.SIGINT, stop)

print(f"worker started (six {six.__version__}, python {sys.version.split()[0]})", flush=True)
n = 0
while running:
    n += 1
    print(f"heartbeat {n}", flush=True)
    time.sleep(10)
print("worker stopped cleanly", flush=True)
