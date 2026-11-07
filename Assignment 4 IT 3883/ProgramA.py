# Program Name: ProgramA.py
# Course: IT3883
# Student Name: Julien McDaniel
# Assignment Number: 4
# Due Date: 11/06/2026
# Purpose: Send a string to Program B and display its response.

import socket

HOST = "127.0.0.1"
PORT = 45000

message = input("Enter a string: ")

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        client.sendall((message + "\n").encode("utf-8"))

        with client.makefile("r", encoding="utf-8") as reader:
            response = reader.readline().rstrip("\n")

        print("Response:", response)

except OSError as error:
    print("Connection error:", error)
    print("Make sure Program B is running first.")
