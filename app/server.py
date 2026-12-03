#!/usr/bin/env python3
"""A tiny standard-library HTTP service."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import signal
import logging

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "8000"))
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("local-service")


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.respond(200, {"status": "ok"})
        elif self.path == "/":
            self.respond(200, {
                "service": "local-service-reliability",
                "message": "Service is running",
                "endpoints": ["/", "/health"],
            })
        else:
            self.respond(404, {"error": "not_found", "path": self.path})

    def log_message(self, fmt, *args):
        logger.info("%s - %s", self.address_string(), fmt % args)


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    server = Server((HOST, PORT), Handler)

    def shutdown_handler(signum, frame):
        logger.info("Received signal %s; shutting down", signum)
        # shutdown() must run from a different thread than serve_forever().
        import threading
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, shutdown_handler)
    signal.signal(signal.SIGINT, shutdown_handler)
    logger.info("Listening on %s:%s", HOST, PORT)
    try:
        server.serve_forever()
    finally:
        server.server_close()
        logger.info("Server stopped")


if __name__ == "__main__":
    main()
