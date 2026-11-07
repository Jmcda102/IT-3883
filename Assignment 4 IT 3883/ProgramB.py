# Program Name: ProgramB.py
# Course: IT3883
# Student Name: Julien McDaniel
# Assignment Number: 4
# Due Date: 11/06/2026
# Purpose: Receive a string from Program A, convert it to uppercase, and send it back.

import socket

HOST = "127.0.0.1"
PORT = 45000

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(1)
        print("Waiting for Program A...")

        connection, address = server.accept()

        with connection:
            with connection.makefile("r", encoding="utf-8") as reader:
                message = reader.readline().rstrip("\n")

            connection.sendall((message.upper() + "\n").encode("utf-8"))
            print("Response sent.")

except OSError as error:
    print("Server error:", error)
