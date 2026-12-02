import socket
import time

for i in range(100):
    with socket.create_connection(("127.0.0.1", 8080)) as conn:
        conn.sendall(f"HELLO{i}\n".encode("utf-8"))

with socket.create_connection(("127.0.0.1", 8080)) as conn:
    for i in range(100):
        conn.sendall(f"HEL\nLO".encode("utf-8"))
        time.sleep(0.5)
        conn.sendall(f"{i}\n".encode("utf-8"))
        time.sleep(0.5)
