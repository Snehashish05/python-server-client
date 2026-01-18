# Import classes
from socket import socket
from threading import Thread
from poem import Poem
from xml.dom.minidom import Document

# Custom thread class for response
class Respond(Thread):
    def __init__(self, clientSocket):
        Thread.__init__(self)
        self.clientSocket = clientSocket

    def run(self):
        name = self.clientSocket.recv(100)
        name = name.decode('utf-8')
        poem = Poem()
        poem.cleanByEnumerate()
        output = poem.getLines(name)

        if(len(output) == 1):
            output = 'NULL'
        else:
            output = self.generateXML(output)
        output = bytes(output, 'utf-8')
        self.clientSocket.send(output)



    def generateXML(self, output):
        doc = Document()

        root = doc.createElement(output[0])
        root.setAttribute("total",str(len(output)-1))

        for index in range(1, len(output)):
            textNode = doc.createTextNode(output[index][1])
            child = doc.createElement("Result")
            child.setAttribute("line",str(output[index][0]))
            child.appendChild(textNode)
            root.appendChild(child)
        
        doc.appendChild(root)
        return doc.toxml()


# Declare server socket
serverSocket = socket()
address = ('127.0.0.1', 5656)

# Bind server socket 
serverSocket.bind(address)
serverSocket.listen(1)


# Manage requests simultaneously
while True:
    clientSocket, clientAddress = serverSocket.accept()
    Respond(clientSocket).start()
