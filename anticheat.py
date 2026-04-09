import os
import psutil
import threading


def anticheat_main(path):
    try:
        os.rename(path, path)
        return False
    except OSError:
        return True


def notepad_check():
    target = "notepad.exe"
    for p in psutil.process_iter():
        if p.name().lower() == target:
            return True
    return False
