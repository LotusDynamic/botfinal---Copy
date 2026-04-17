
import webhandler

if __name__ == "__main__":
    host = "0.0.0.0"
    port = 5000
    server = webhandler.HTTPServer((host, port), webhandler.WebhookHandler)
    print(f"Server running at http://{host}:{port}/webhook")
    server.serve_forever()
