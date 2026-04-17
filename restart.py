
import subprocess
import threading
import log

restart_path = "restart.bat"

def startnew():
    subprocess.Popen(
        [restart_path],
        shell=True,
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )

def restart(logger : log.log):

    logger.thread_log_general(phone_no=0,reason="INFO", content=" Flask APP Terminated")

    startnew()

    exit()