import requests
import os
import mimetypes

class templates:
    
    def __init__(self, access_tkn, phone_id, Version,BM1,BM2,BM3):
        pass
        self._ACCESS_TOKEN = access_tkn
        self._PHONE_NUMBER_ID = phone_id
        self._VERSION = Version
        self._BM1 = BM1
        self._BM2 = BM2
        self._BM3 = BM3

    def Start(self,recipient_number):
        self.Send_adm_open(recipient_number)
        self.Send_General(recipient_number=recipient_number)
        self.ask_to_inquire(recipient_number)
        pass

    def Send_imageonly(self, recipient_number,image_url):

        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "image",
            "image": {
                "link": image_url  # Must be a valid, public image URL
            }
        }
        
        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()

    def ask_to_inquire(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
                "interactive": {
                    "type": "button",
                    "body": {
                        "text": "You can notify us by requesting an inquiry!"
                    },
                    "footer": {
                        "text": "Achievers Classes, AIROLI."
                    },
                    "action": {
                        "buttons": [
                            {
                                "type": "reply",
                                "reply": {
                                    "id": "btn1",
                                    "title": "Request an inquiry"
                                }
                            }
                        ]
                    }
                }
            }

        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()

    def Send_inquiry(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
                "interactive": {
                    "type": "button",
                    "body": {
                        "text": "Request an Inquiry here..."
                    },
                    "footer": {
                        "text": "Achievers Classes, AIROLI"
                    },
                    "action": {
                        "buttons": [
                            {
                                "type": "reply",
                                "reply": {
                                    "id": "btn1",
                                    "title": "school inquiry"
                                }
                            },
                            {
                                "type": "reply",
                                "reply": {
                                    "id": "btn2",
                                    "title": "commerce inquiry"
                                }
                            },
                            {
                                "type": "reply",
                                "reply": {
                                    "id": "btn3",
                                    "title": "science inquiry"
                                }
                            }
                        ]
                    }
                }
            }

        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()

    def Send_inquiry_commerce(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",   # required
                "body": {           # WhatsApp requires 'body', not 'header' for button text
                    "text": "The student wants to inquire for..."
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI"
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "11th Standard"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn2",
                                "title": "12th Standard"
                            }
                        }
                    ]
                }
            }
        }

        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()

    def Send_inquiry_science(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data1 = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",   # required
                "body": {           # WhatsApp requires 'body', not 'header' for button text
                    "text": "The student wants to inquire for ..."
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI"
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "11th Standard"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn2",
                                "title": "12th Standard"
                            }
                        }
                    ]
                }
            }
        }

        data2 = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",   # required
                "body": {           # WhatsApp requires 'body', not 'header' for button text
                    "text": "The student wants to inquire for comp..."
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI"
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "JEE Mains/Advance"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn2",
                                "title": "NEET"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn3",
                                "title": "MH CET"
                            }
                        }
                    ]
                }
            }
        }

        response1 = requests.post(url, headers=headers, json=data1)
        response2 = requests.post(url, headers=headers, json=data2)

        print(response1.status_code, response1.text)
        print(response2.status_code, response2.text)

        return response1.json(),response2.json()

    def Send_inquiry_school_board(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",
                "body": {
                    "text": "*The student wants to inquire for...*"
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI"
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "SSC board"
                            }
                            
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn2",
                                "title": "CBSE board"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn3",
                                "title": "ICSE"
                            }
                        }
                    ]
                }
            }
        }
        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()

    def Send_inquiry_school_std(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data1 = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",
                "body": {
                    "text": "*The student wants to inquire for...*"
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI"
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "10th Standard"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn2",
                                "title": "9th Standard"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn3",
                                "title": "8th Standard"
                            }
                        }
                    ]
                }
            }
        }

        data2 = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",
                "body": {
                    "text": "\n"
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "7th std"
                            }
                        }
                    ]
                }
            }
        }
        response1 = requests.post(url, headers=headers, json=data1)
        response2 = requests.post(url, headers=headers, json=data2)

        print(response1.status_code, response1.text)
        print(response1.status_code, response2.text)

        return response1.json(), response2.json()

    def Send_General(self, recipient_number):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "button",
                "header": {
                    "type": "image",
                    "image": {
                        "link": self._BM3
                    }
                },
                "body": {
                    "text": "📢 Admissions Open!\nChoose an option below:"
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI."
                },
                "action": {
                    "buttons": [
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn1",
                                "title": "science pamplets"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn2",
                                "title": "commerce pamplets"
                            }
                        },
                        {
                            "type": "reply",
                            "reply": {
                                "id": "btn3",
                                "title": "school pamplets"
                            }
                        }
                    ]
                }
            }
        }
        
        response = requests.post(url, headers=headers, json=data)

        # print(response.status_code, response.text)

        return response.json()

    def Send_adm_open(self, recipient_number):

        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }
        
        data = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": recipient_number,
            "type": "interactive",
            "interactive": {
                "type": "cta_url",
                "header": {
                    "type": "image",
                    "image": {
                        "link": self._BM1
                    }
                },
                "body": {
                    "text": (f" 📢 *We Are Open For Admissions!* \n • Smart Classrooms \n • Personal Attention \n • Experienced Tutor")
                },
                "action": {
                    "name": "cta_url",
                    "parameters": {
                        "display_text": "Visit Our Website!",
                        "url": "https://achieversclasses.in"
                    }
                },
                "footer": {
                    "text": "Achievers Classes, AIROLI"
                }
            }
        }

        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()

    def Notify(self,receiver_number,content,email="ishan120210@outlook.com"):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }
        data = data = {
            "messaging_product": "whatsapp",
            "to": receiver_number,
            "type": "text",
            "text": {
                "body": f"*{content}*\n\n{email}"

            }
        }

        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()
    
    def Successful_Inquiry(self,receiver_number,content):
        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }
        data = data = {
            "messaging_product": "whatsapp",
            "to": receiver_number,
            "type": "text",
            "text": {
                "body": f"You ({receiver_number}), have successfully requested an inquiry for {content}"

            }
        }

        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()
    
    def upload_whatsapp_media(self,filename):
        # Ensure the file path always points to the "assets" folder
        file_path = os.path.join("assets", filename)

        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/media"
        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}"
        }

        # Detect MIME type automatically
        mime_type, _ = mimetypes.guess_type(file_path)
        if mime_type is None:
            mime_type = "application/octet-stream"  # fallback

        try:
            with open(file_path, 'rb') as f:
                files = {
                    'file': (os.path.basename(file_path), f, mime_type),
                }
                data = {
                    "messaging_product": "whatsapp",
                    "type": "image"
                }

                response = requests.post(url, headers=headers, data=data, files=files)

            if response.status_code == 200:
                media_id = response.json().get('id')
                print(f"Successfully uploaded! Media ID: {media_id}")
                return media_id
            else:
                print(f"Upload failed: {response.status_code} - {response.text}")
                return None

        except Exception as e:
            print(f"Exception during media upload: {e}")
            return None

    def Send_imagewith_ID(self, recipient_number,image_id):

        url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": recipient_number,  # e.g. "919876543210"
            "type": "image",
            "image": {
                "id": image_id  # returned from upload_whatsapp_media()
                }
        }
        
        response = requests.post(url, headers=headers, json=data)

        print(response.status_code, response.text)

        return response.json()
    
    def NotifyFile(self, receiver_number, file_path, caption="", email="ishan120210@outlook.com"):
        # Step 1: Upload the local file to WhatsApp servers
        upload_url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/media"
        headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}"
        }

        # Detect MIME type (Excel .xlsx will be application/vnd.openxmlformats-officedocument.spreadsheetml.sheet)
        mime_type, _ = mimetypes.guess_type(file_path)
        if not mime_type:
            mime_type = "application/octet-stream"  # fallback

        files = {
            "file": (os.path.basename(file_path), open(file_path, "rb"), mime_type),
        }
        data = {
            "messaging_product": "whatsapp"  # REQUIRED
        }

        upload_response = requests.post(upload_url, headers=headers, files=files, data=data)
        print("Upload:", upload_response.status_code, upload_response.text)

        if upload_response.status_code != 200:
            return {"error": "Upload failed", "details": upload_response.text}

        media_id = upload_response.json().get("id")

        # Step 2: Send the file using the media_id
        send_url = f"https://graph.facebook.com/{self._VERSION}/{self._PHONE_NUMBER_ID}/messages"
        send_headers = {
            "Authorization": f"Bearer {self._ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }
        payload = {
            "messaging_product": "whatsapp",
            "to": receiver_number,
            "type": "document",
            "document": {
                "id": media_id,
                "caption": f"{caption}\n\n{email}"
            }
        }

        send_response = requests.post(send_url, headers=send_headers, json=payload)
        print("Send:", send_response.status_code, send_response.text)

        return send_response.json()