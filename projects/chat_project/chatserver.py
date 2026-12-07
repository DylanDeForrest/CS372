import socket
import select
import sys

from packets import send_packet, get_next_packet


def broadcast(clients, packet):
    for client in clients:
        send_packet(client, packet)


def main():
    port = int(sys.argv[1])

    listener = socket.socket()
    listener.bind(("", port))
    listener.listen()

    sockets = [listener]
    buffers = {}
    nicks = {}

    while True:
        ready, _, _ = select.select(sockets, [], [])

        for s in ready:

            if s == listener:
                client, address = listener.accept()

                sockets.append(client)
                buffers[client] = b""

            else:
                try:
                    data = s.recv(4096)
                except ConnectionResetError:
                    data = b""

                if not data:
                    sockets.remove(s)
                    del buffers[s]
                    s.close()

                    if s in nicks:
                        nick = nicks[s]
                        del nicks[s]

                        broadcast(nicks, {
                            "type": "leave",
                            "nick": nick
                        })

                    continue

                buffers[s] += data

                while True:
                    packet, buffers[s] = get_next_packet(buffers[s])

                    if packet is None:
                        break

                    if packet["type"] == "hello":
                        nicks[s] = packet["nick"]

                        broadcast(nicks, {
                            "type": "join",
                            "nick": nicks[s]
                        })

                    elif packet["type"] == "chat":
                        broadcast(nicks, {
                            "type": "chat",
                            "nick": nicks[s],
                            "message": packet["message"]
                        })


main()