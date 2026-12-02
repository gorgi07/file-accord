import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind(("127.0.0.1", 8080))
    server.listen()

    while True:
        conn, addr = server.accept()

        with conn:
            buffer = bytearray()

            while True:
                chunk = conn.recv(1024)
                if not chunk:
                    if buffer:
                        print("Соединение закрыто во время трансляции. Data: ", bytes(buffer))
                    break

                buffer.extend(chunk)

                while (end := buffer.find(b"\n")) != -1:
                    message = buffer[:end]
                    del buffer[:end + 1]
                    print("Зафиксированная часть: ", message.decode("utf-8"))
