
import subprocess
import sys,os
# import threading
import log
import state
# import webhandler

restart_path = "main.py"

# def stop_server():
#     webhandler.server_alive = False

def startnew():
    # subprocess.Popen(
    #     [restart_path],
    #     shell=True,
    #     creationflags=subprocess.CREATE_NEW_CONSOLE
    # )

    subprocess.Popen([sys.executable, restart_path])


def restart(logger : log.log):

    logger.thread_log_general(phone_no=0,reason="INFO", content=" Flask APP Terminated")

    startnew()

    state.server_alive = False

    sys.exit()
    # os._exit(0)
