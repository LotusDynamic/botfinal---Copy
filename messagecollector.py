import os

class MessageCollector:
    def __init__(self):
        os.makedirs("messagecollector", exist_ok=True) 

        # self.phone_no = phone
        # # self.path = f"\\messagecollector\\{phone}.temp"
        # file = open(f"\\messagecollector\\{phone}.temp",
        #             "w")
        # file.close()
        # pass

    def add(self,phone,content):

        path = os.path.join("messagecollector", f"{phone}.temp")

        file = open(path,
                    "a")
        file.write(content)
        file.close()

    def full(self,phone):
        path = os.path.join("messagecollector", f"{phone}.temp")

        file = open(path,
                    "r")
        content = file.read()
        file.close()
        open (path,"w")
        return content
    