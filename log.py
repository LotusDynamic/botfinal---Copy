import threading
# import time
from datetime import datetime
import os

class log:
    # File paths for logs
    _general_log = os.path.join("log", "General.log")
    _Inquiry_log = os.path.join("log", "Inquiry.log")

    # Locks to prevent race conditions
    _gen_lock = threading.Lock()
    _inq_lock = threading.Lock()

    def __init__(self):
        # Ensure log directory exists
        os.makedirs("log", exist_ok=True)

    def get_timestamp(self):
        """Return current timestamp as string."""
        now = datetime.now()
        return now.strftime("%d-%m-%Y %H:%M:%S")

    def _log_general(self, phone_no, reason="INFO", content=""):
        """Write to General.log safely with lock."""
        with self._gen_lock:  # ensures only one thread writes at a time
            with open(self._general_log, "a") as file:
                file.write(f"\n# {self.get_timestamp()} -- {reason} -- {phone_no} -- {content}")

    def _log_inquiry(self, phone_no, display_name, content=""):
        """Write to Inquiry.log safely with lock."""
        with self._inq_lock:  # ensures only one thread writes at a time
            with open(self._Inquiry_log, "a") as file:
                file.write(f"\n# {self.get_timestamp()} -- {phone_no} -- ({display_name}) -- {content}")

    def thread_log_general(self, phone_no, reason="INFO", content=""):
        """Spawn a thread to log general info."""
        t = threading.Thread(target=self._log_general, args=(phone_no, reason, content))
        t.start()

    def thread_log_inquiry(self, phone_no, display_name, content=""):
        """Spawn a thread to log inquiry info."""
        t = threading.Thread(target=self._log_inquiry, args=(phone_no, display_name, content))
        t.start()


# Example usage:
# logger = log()
# logger.thread_log_general(phone_no=911, content="System started")
# logger.thread_log_inquiry(phone_no=911, display_name="John Doe", content="Inquiry received")