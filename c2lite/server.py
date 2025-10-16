#!/usr/bin/env python3
\"\"\"C2-Lite server (educational only).
Listens for beacons, responds with simple tasks (strings). Logs all activity.
\"\"\"
import socket, threading, json, time

HOST = '0.0.0.0'
PORT = 8888

clients = []

def handle_client(conn, addr):
    with conn:
        print(f'[+] Connected {addr}')
        while True:
            data = conn.recv(4096)
            if not data:
                break
            try:
                msg = json.loads(data.decode())
            except Exception:
                print('[-] Bad message')
                break
            print(f'[{addr}] BEACON: {msg}')
            # respond with a safe "task" (no execution)
            resp = {"task":"noop","message":"keep-alive","timestamp":time.time()}
            conn.sendall(json.dumps(resp).encode())
        print(f'[-] Disconnected {addr}')

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f'[+] C2-Lite listening on {HOST}:{PORT}')
    try:
        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_client, args=(conn,addr))
            t.start()
    except KeyboardInterrupt:
        print('Shutting down')
    finally:
        s.close()

if __name__ == '__main__':
    main()
