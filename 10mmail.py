import requests
from bs4 import BeautifulSoup

def getemailandphpsessid():
    ss = requests.session()
    resp = ss.get('https://10minutemail.net') 
    email = BeautifulSoup(resp.text, 'html.parser').find(class_='mailtext')['value'] #get address
    phpsessid = ss.cookies.get_dict()['PHPSESSID'] #get cookie
    return email,phpsessid

def getmailtext(phpsessid):
    cooks = {
        "PHPSESSID": phpsessid
    }
    getmess = requests.get('https://10minutemail.net/mailbox.ajax.php?_='+ str(round(time.time()+6000)),cookies=cooks) #get mailbox 
    linkmess = 'https://10minutemail.net/' + BeautifulSoup(getmess.text, 'html.parser').a['href'] #get newest mail url
    mess = BeautifulSoup(requests.get(linkmess,cookies=cooks).text, 'html.parser') #get html of mail
    tex = mess.find(class_='break-all mailinhtml') # class 'break-all mailinhtml' it for normal text 
    #tex = mess.find(class_='mailinhtml') # class 'mailinhtml' it for HTML
	
	
	#END
