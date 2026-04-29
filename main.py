import socket
from request import parse_request
from response import build_response
from router import router_handler



'''
                                HTTP REQUEST STRUCTURE

                                                    HEADER SECTION
                                GET /api/users/123?include=post HTTP/1.1  (Request Line)

                                Host: localhost:8080 (Header)
                                Content-Type: application/json  (Header)
                                Authorization: Bearer abc123 (Header)
                                Blank line \r\n\r\n
                                                    BODY SECTION
                                {"name" : "Habeebullah"}
'''


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind(("localhost", 8080))
   
server.listen(5)

print("Server ready on http://localhost:8080")

while True:
    client_address, rel_port = server.accept()

    raw_data = client_address.recv(1024)

    request = parse_request(raw_data)
    print(request["method"], request["path"])
    response = router_handler(request)
    client_address.sendall(response)

    client_address.close()





