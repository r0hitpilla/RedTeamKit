#!/usr/bin/env python3
\"\"\"C2-Lite beacon client (educational only).
Periodically sends status to server and prints server 'task' responses.
No shell execution: tasks are informational only.
\"\"\"
import socket, json, time, platform
SERVER = '127.0.0.1'
PORT = 8888
INTERVAL = 10

def beacon_loop():
    while True:
        try:
            s = socket.create_connection((SERVER,PORT), timeout=5)
            payload = {
                "hostname": platform.node(),
                "platform": platform.system(),
                "time": time.time()
            }
            s.sendall(json.dumps(payload).encode())
            data = s.recv(4096)
            if data:
                resp = json.loads(data.decode())
                print("[*] Received task:", resp)
            s.close()
        except Exception as e:
            print("[-] Beacon error:", e)
        time.sleep(INTERVAL)

if __name__=='__main__':
    beacon_loop()
