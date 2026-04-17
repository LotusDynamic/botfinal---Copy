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

    def add_list(self,phoneno,name):
        path = os.path.join("UserData", ".Allphones.data")
        file = open(path,"a+")

        buffer = False
        for line in file.readlines():
            if phoneno in line:
                buffer = True
                pass
            else:
                # file.write(f"{phoneno} ({name}) \n")
                pass
        if not buffer:
            file.write(f"{phoneno} ({name}) \n")
        file.close()
            

    def action(self,phoneno,content):
        path = os.path.join("UserData", f"{phoneno}.data")
        file = open(path,"w")
        file.write(f"# {self.get_timestamp()} {content}")
        file.close()
        