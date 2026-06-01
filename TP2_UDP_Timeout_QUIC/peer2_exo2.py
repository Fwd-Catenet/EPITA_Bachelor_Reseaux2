import sys
import select
from udp_network import create_udp_socket, bind_socket, send_message, receive_message

UDP_IP = "127.0.0.1"
UDP_PORT = 5005

sock = create_udp_socket()
bind_socket(sock, UDP_IP, UDP_PORT)

peer_addr = None
print("Peer2 UDP chat started. Waiting for messages...")

while True:
    readable, _, _ = select.select([sys.stdin, sock], [], [])

    for r in readable:
        if r == sock:
            msg, addr = receive_message(sock)
            peer_addr = addr

            if msg and "|" in msg and not msg.startswith("ACK|"):
                parts = msg.split("|", 2)
                if len(parts) == 3:
                    sn = int(parts[0])
                    length = int(parts[1])
                    data = parts[2]
                    
                    print(f"\n[DATA] {data} | [SN] {sn} | [LEN] {length}")
                    
                    ack_val = sn + length
                    ack_msg = f"ACK|{ack_val}"
                    send_message(sock, ack_msg, peer_addr[0], peer_addr[1])
                    print(f"[Console] ACK envoye : {ack_msg}")
                    
                    print(f"Peer1: {data}")
                    print("\nYou: ", end="")

        elif r == sys.stdin:
            if peer_addr:
                message = sys.stdin.readline().strip()
                if message:
                    send_message(sock, message, peer_addr[0], peer_addr[1])
