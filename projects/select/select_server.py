# Example usage:
#
# python select_server.py 3490

import sys
import socket
import select


def run_server(port):
    server = socket.socket()
    server.bind(("", port))
    server.listen()

    sockets = [server]

    print("waiting for connections")

    while True:
        readable, _, _ = select.select(sockets, [], [])

        for sock in readable:
            if sock == server:
                client, address = server.accept()
                sockets.append(client)
                print(f"{address}: connected")

            else:
                data = sock.recv(4096)
                address = sock.getpeername()

                if data:
                    print(f"{address} {len(data)} bytes: {data}")
                else:
                    print(f"{address}: disconnected")
                    sockets.remove(sock)
                    sock.close()


#--------------------------------#
# Do not modify below this line! #
#--------------------------------#

def usage():
    print("usage: select_server.py port", file=sys.stderr)

def main(argv):
    try:
        port = int(argv[1])
    except:
        usage()
        return 1

    run_server(port)

if __name__ == "__main__":
    sys.exit(main(sys.argv))
