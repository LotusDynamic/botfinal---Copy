
# import webhandler
# import state

# import sys
# from http.server import HTTPServer, BaseHTTPRequestHandler

# # server_alive = True

# host = "0.0.0.0"
# port = 5000
# server = HTTPServer((host, port), webhandler.WebhookHandler)

# print(f"Server running at http://{host}:{port}/webhook")

# try:
#     while state.server_alive:
#         # sys.exit()
#         server.handle_request()   # processes one request at a time
# except SystemExit:
#     # sys.exit() raises SystemExit, so you can catch it here
#     print("sys.exit() called, shutting down...")
#     state.server_alive = False
#     server.server_close()
#     raise 

# print("Server stopped")


import webhandler
from flask import Flask, request, jsonify


app = Flask(__name__)

# APP VERIFICATION
@app.route("/webhook", methods=["GET"])
def verify():
    # Meta sends these 3 parameters
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    
    if token == webhandler.VERIFY_TOKEN:
        return challenge, 200 # Must return ONLY the challenge text
    return "Verification failed", 403

# APP WEBHOOK
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    webhandler.afterjsonload(data)

    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    print( "# Process handed to Flask app. \a" )
    webhandler.logger.thread_log_general(phone_no=0,reason="INFO", content=" Flask APP Initiated")
    app.run(port=5000)
