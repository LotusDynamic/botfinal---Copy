import os
from datetime import datetime

class customers:
    pass

    def __init__(self):
        os.makedirs("UserData", exist_ok=True) 

    def get_timestamp(self):
        now = datetime.now()
        timestamp = now.strftime("%d-%m-%Y %H:%M:%S")
        return timestamp

    def add_list(self, phoneno, name):
        path = os.path.join("UserData", ".Allphones.data")

        # Ensure directory exists
        os.makedirs(os.path.dirname(path), exist_ok=True)

        buffer = False
        # Open in read+append mode
        with open(path, "a+") as file:
            file.seek(0)  # rewind to start before reading
            for line in file.readlines():
                if phoneno in line:
                    buffer = True
                    break  # no need to keep scanning once found

            if not buffer:
                file.write(f"{phoneno} ({name})\n")
                file.flush()
            

    def action(self,phoneno,content):
        path = os.path.join("UserData", f"{phoneno}.data")
        file = open(path,"w")
        file.write(f"# {self.get_timestamp()} {content}")
        file.close()
        