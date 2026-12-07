import socket
import sys
import threading

from packets import send_packet, get_next_packet
from chatui import init_windows, read_command, print_message, end_windows


def receive_messages(s):
    buffer = b""

    while True:
        data = s.recv(4096)

        if not data:
            break

        buffer += data

        while True:
            packet, buffer = get_next_packet(buffer)

            if packet is None:
                break

            if packet["type"] == "chat":
                print_message(packet["nick"] + ": " + packet["message"])

            elif packet["type"] == "join":
                print_message("*** " + packet["nick"] + " has joined the chat")

            elif packet["type"] == "leave":
                print_message("*** " + packet["nick"] + " has left the chat")


def main():
    nick = sys.argv[1]
    host = sys.argv[2]
    port = int(sys.argv[3])

    s = socket.socket()
    s.connect((host, port))

    init_windows()

    send_packet(s, {
        "type": "hello",
        "nick": nick
    })

    thread = threading.Thread(target=receive_messages, args=(s,))
    thread.start()

    while True:
        message = read_command(nick + "> ")

        if message == "/q":
            break

        send_packet(s, {
            "type": "chat",
            "message": message
        })

    s.shutdown(socket.SHUT_RDWR)
    thread.join()
    s.close()
    end_windows()


main()