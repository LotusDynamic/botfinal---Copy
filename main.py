
import webhandler
import state

# if __name__ == "__main__":
#     host = "0.0.0.0"
#     port = 5000
#     global server

#     server = webhandler.HTTPServer((host, port), webhandler.WebhookHandler)
    
#     print(f"Server running at http://{host}:{port}/webhook")
#     server.serve_forever()


import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

# server_alive = True

host = "0.0.0.0"
port = 5000
server = HTTPServer((host, port), webhandler.WebhookHandler)

print(f"Server running at http://{host}:{port}/webhook")

try:
    while state.server_alive:
        # sys.exit()
        server.handle_request()   # processes one request at a time
except SystemExit:
    # sys.exit() raises SystemExit, so you can catch it here
    print("sys.exit() called, shutting down...")
    state.server_alive = False
    server.server_close()
    raise 

print("Server stopped")

