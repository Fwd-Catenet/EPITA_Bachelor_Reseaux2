import socket

server = "127.0.0.1"
port = 1025

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    
    client.connect((server, port))
    client.send(b"HELO crepes.fr\r\n")
    client.send(b"MAIL FROM: <alice@crepes.fr>\r\n")
    client.send(b"RCPT TO: <bob@hamburger.edu>\r\n")
    client.send(b"DATA\r\n")

    message = (
        "From: alice@crepes.fr\r\n"
        "To: bob@hamburger.edu\r\n"
        "Subject: Recipient\r\n"
        "\r\n"
        "Do you like ketchup?\r\n"
        "How about pickles?\r\n"
        "\r\n.\r\n"
    )
    
    client.send(message.encode())
    client.send(b"QUIT\r\n")
