################## IMPORTS ############################################

# from flask import Flask, request, jsonify
import os
from dotenv import load_dotenv

import functions
import log
import messagecollector
import customer 
import envEditor
# import Hash
# import restart
# import commandrouting
# import webhandler

################  ALL PAMPETS  #############################################

BM1 = "https://achieversclasses.in/BM1.png"
BM2 = "https://achieversclasses.in/BM2.png"
BM3 = "https://achieversclasses.in/BM3.png"

################# CONFIGURATION ####################################

# This looks for a .env file and loads the variables
load_dotenv() 

ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
PHONE_NUMBER_ID = os.getenv('PHONE_NUMBER_ID')
VERSION = os.getenv('VERSION')
VERIFY_TOKEN = os.getenv('VERIFY_TOKEN')
CREATOREMAIL = os.getenv('CREATOREMAIL')
COMPHONENO = os.getenv('COMPHONENO')
SCIPHONENO = os.getenv('SCIPHONENO')
HASH = os.getenv('HASH')


print( "# .env Configuration Completed \a" )

############################# Temps ################################

# temp = functions.templates(access_tkn=ACCESS_TOKEN,
#                            phone_id=PHONE_NUMBER_ID,
#                            Version=VERSION,
#                            BM1=BM1,
#                            BM2=BM2,
#                            BM3=BM3)

logger = log.log()

msgcollector = messagecollector.MessageCollector()

UsrDat = customer.customers()

configEditor = envEditor.envEditor()