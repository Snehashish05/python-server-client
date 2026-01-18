# Import classes
from socket import socket
from xml.sax import parseString
from parser import Handler

# Bind client socket
clientSocket = socket()
address = ('127.0.0.1', 5656)


# Connection to server 
clientSocket.connect(address)

# Prepare client query
word = input("Enter a word: ")
word = bytes(word, 'utf-8')
clientSocket.send(word)
response = clientSocket.recv(1000)
response = response.decode('utf-8')
if response == 'NULL':
    print("\nWord not found!")
else:
    parseString(response, Handler())
    print()
