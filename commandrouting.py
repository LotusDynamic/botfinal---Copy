import sys

from setupall import *
import setupall
import Hash
import restart
import excelmaker

# from main import server

import functions
import state

temp = functions.templates(access_tkn=setupall.ACCESS_TOKEN,
                           phone_id=setupall.PHONE_NUMBER_ID,
                           Version=setupall.VERSION,
                           BM1=setupall.BM1,
                           BM2=setupall.BM2,
                           BM3=setupall.BM3)

wb = excelmaker.ExcelMaker()

def route_command(sender_id, message_body, display_name):
    # Command routing
    if message_body == "Get Information":
        print("error before")
        temp.Start (sender_id)
        print("error after")
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="Start")
        
    elif message_body == "general pamplets":
        
        temp.Send_General (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="general pamplets")

    elif message_body == "science pamplets":
        temp.Send_imageonly (sender_id, BM1)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="science pamplets")

    elif message_body == "commerce pamplets":
        temp.Send_imageonly (sender_id, BM2)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="commerce pamplets")

    elif message_body == "school pamplets":
        temp.Send_imageonly (sender_id, BM3)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="school pamplets")

    elif message_body == "Request an inquiry":
        temp.Send_inquiry (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="Request for inquiry")

    elif message_body == "commerce inquiry":
        temp.Send_inquiry_commerce (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="commerce inquiry")
        msgcollector.add(sender_id,"Commerce - ")

    elif message_body == "science inquiry":
        temp.Send_inquiry_science (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="science inquiry")
        msgcollector.add(sender_id,"Science - ")
        

    elif message_body == "school inquiry":
        temp.Send_inquiry_school_board (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="school inquiry")
        msgcollector.add(sender_id,"School - ")

    elif message_body == "SSC board":
        temp.Send_inquiry_school_std (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="SSC board")
        msgcollector.add(sender_id,"SSC Board - ")

    elif message_body == "CBSE board":
        temp.Send_inquiry_school_std(sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="CBSE Board")
        msgcollector.add(sender_id,"CBSE Board - ")

    elif message_body == "ICSE board":
        temp.Send_inquiry_school_std(sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="ISCE Board")
        msgcollector.add(sender_id,"ISCE Board - ")

    elif message_body == "12th Standard":

        msgcollector.add(sender_id,"12th Standard")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="12th")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)

        if "Science" in final:
            temp.Notify(SCIPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)
            
        else:
            temp.Notify(COMPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)

    elif message_body == "11th Standard":
        
        msgcollector.add(sender_id,"11th Standard")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="11th")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)

        if "Science" in final:
            temp.Notify(SCIPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)
            
        else:
            temp.Notify(COMPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)

    elif message_body == "10th Standard":

        msgcollector.add(sender_id,"10th Standard")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="10th")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)


        temp.Successful_Inquiry(sender_id,final)
        
        temp.Notify(COMPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)

    elif message_body == "9th Standard":
        
        msgcollector.add(sender_id,"9th Standard")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="9th")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)
        
        temp.Notify(COMPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)

    elif message_body == "8th Standard":
        
        msgcollector.add(sender_id,"8th Standard")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="8th")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)
        
        temp.Notify(COMPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)
        
    elif message_body == "7th Standard":
        
        msgcollector.add(sender_id,"7th Standard")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="7th")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)
        
        temp.Notify(COMPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)
            
    elif message_body == "JEE Mains/Advance":
        
        msgcollector.add(sender_id,"JEE Mains/Advance")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="JEE Mains/Advance")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)
        
        temp.Notify(SCIPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)
            
    elif message_body == "NEET":
        
        msgcollector.add(sender_id,"NEET")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="NEET")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)
        
        temp.Notify(SCIPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)
            
    elif message_body == "MH CET":
        
        msgcollector.add(sender_id,"MH CET")
        final = msgcollector.full(sender_id)

        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="MH CET")
        logger.thread_log_inquiry(sender_id, display_name=display_name, content=final)
        temp.Successful_Inquiry(sender_id,final)
        temp.Notify(SCIPHONENO,
                    content=f"{sender_id} ({display_name}) inquired for {final}",
                    email=CREATOREMAIL)

    if message_body == "Hi! I am interested in your classes. Can you please provide me with more information?":
        
        temp.Start (sender_id)
        logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="Start")


    else:
        
        if "change" in message_body: #change setting value password
            (config,val,password) = configEditor.extract_change_parts(message_body)

            if Hash.get_hash(password) == HASH:
                
                print(configEditor.update_env_variable(config,val,".env"))

                temp.Notify(sender_id,f"{config} changed...","-bot")

                restart.restart(logger)

                pass
            else :
                temp.Notify(sender_id,"password incorrect you sussy baka...",f"{config} not changed")

            pass

        if "excel" in message_body: #change setting value password
            (password) = configEditor.extract_excel_arg(message_body)

            if Hash.get_hash(password) == HASH:
                
                print(f"# Excel requested by {display_name} ({sender_id})")



                temp.NotifyFile(sender_id, file_path=wb.make_excel(), caption="Here is the Excel file with all inquiries.", email=CREATOREMAIL)

                pass
            else :
                temp.Notify(sender_id,"password incorrect you sussy baka...",f"{config} not changed")

            pass

        if message_body == "easter 5_4_2026":
            
            temp.Notify(sender_id,"Easter Egg!")
        if message_body == "CREATOREMAIL":
            
            temp.Notify(sender_id,"Creator's email is: "+CREATOREMAIL)
        # if message_body == "FORCE":
        #     # sys.exit()
        #     state.server_alive = False
        else:
            logger.thread_log_general(sender_id,
                                    reason="MSG",
                                    content="other")
    
    UsrDat.add_list(sender_id,display_name)
    UsrDat.action(sender_id,message_body)