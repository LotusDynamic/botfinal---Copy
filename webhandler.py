from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json
import threading

from setupall import *

import commandrouting


def afterjsonload(data):
        try:
            entry = data['entry'][0]
            changes = entry['changes'][0]
            value = changes['value']

            if "messages" in value:
                message = value['messages'][0]
                sender_id = message['from']
                message_body = None

                # Extract display name from contacts
                contacts = value.get("contacts", [])
                display_name = None
                if contacts:
                    display_name = contacts[0].get("profile", {}).get("name")

                # Handle different message types
                if "text" in message:
                    message_body = message["text"]["body"]

                elif "interactive" in message:
                    interactive_type = message["interactive"]["type"]
                    if interactive_type == "button_reply":
                        message_body = message["interactive"]["button_reply"]["title"]
                    elif interactive_type == "list_reply":
                        message_body = message["interactive"]["list_reply"]["title"]

                elif "image" in message:
                    message_body = "[Image received]"

                else:
                    message_body = "[Unsupported message type]"

                print(f"Received: '{message_body}' from {sender_id} ({display_name})")

                commandrouting.route_command(sender_id, message_body, display_name)

        except Exception as e:
            print(f"Error processing and sending message: {e}")

# class WebhookHandler(BaseHTTPRequestHandler):
#     def do_GET(self):
#         # Parse query string
#         query = parse_qs(urlparse(self.path).query)
#         token = query.get("hub.verify_token", [None])[0]
#         challenge = query.get("hub.challenge", [None])[0]

#         if token == VERIFY_TOKEN and challenge:
#             self.send_response(200)
#             self.end_headers()
#             self.wfile.write(challenge.encode())
#         else:
#             self.send_response(403)
#             self.end_headers()
#             self.wfile.write(b"Verification failed")


#     def do_POST(self):
#         # Read request body
#         content_length = int(self.headers.get("Content-Length", 0))
#         body = self.rfile.read(content_length)
#         try:
#             data = json.loads(body)
#             # print("Webhook event received:", json.dumps(data, indent=2))

#             t = threading.Thread(target=afterjsonload, args=(data,))

#             t.start()

#         except Exception as e:
#             print("Error parsing JSON:", e)

#         self.send_response(200)
#         self.end_headers()
#         self.wfile.write(b"EVENT_RECEIVED")

