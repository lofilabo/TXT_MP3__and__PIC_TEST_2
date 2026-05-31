from gtts import gTTS
import os

import subprocess

ii=0

language = 'en'

with open('input.txt', encoding='utf8') as f:
    for line in f:
        #ii = ii + 1
        thisline = line.strip()
        #thisline = line
        #print("thisline: " + thisline)
        #print("brk")
        #print(ii)


        #if (thisline[-2:] != "\r\n"):
        if (thisline != ""):
                ii = ii + 1
                myobj = gTTS(thisline, lang=language, slow=False)
                curtext1 =  str(ii)
                #curtext1 = "0".format(curtext)
                curtext1 = f"{curtext1:0>7}"
                curtext2 = "output/" + curtext1 
                curtext3 = curtext2 + ".mp3"
                print(curtext3)
                myobj.save(curtext3)
                #os.system("start welcome.mp3")
        

#mytext = 'Welcome to GeeksforGeeks Joe!'
#mytext = 'It is good to see you!'




"""
mytext = 'This is a demonstration.  A true demonstration!'

language = 'en'

myobj = gTTS(text=mytext, lang=language, slow=True)
myobj.save("welcome0001.mp3")
#os.system("start welcome.mp3")
"""


#subprocess.run(['mp3wrap','out.mp3', '*.mp3' ])
#res = subprocess.run(["python3", "--version"], capture_output=True, text=True)
#print(res.stdout)


