from datetime import datetime

def log_event(case_id, action):

    with open("audit.log","a") as f:

        f.write(
            f"{datetime.now()} | "
            f"{case_id} | "
            f"{action}\n"
        )