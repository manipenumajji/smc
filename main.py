import requests
import hmac
import hashlib
import time
import json
import pandas as pd
from dotenv import load_dotenv
import os 
load_dotenv(r"C:\Users\ytman\OneDrive\Desktop\SMC\api\api.env")
API_KEY=os.getenv("COINDCX_API_KEY")
SECRET=os.getenv("COINDCX_SECRET").encode()
#generate signature
timestamp=int(round(time.time()*1000))
body={"timestamp":timestamp}
json_body=json.dumps(body,separators=(',',':'))
signature=hmac.new(SECRET,json_body.encode(),hashlib.sha256).hexdigest()
headers={"content-type":"application/json",
         "X-AUTH-APIKEY":API_KEY,
        "X-AUTH-SIGNATURE":signature}
#fetch candles
coin="B-XRP_USDT"
interval="4h"
url=f"https://public.coindcx.com/market_data/candles?pair={coin}&interval={interval}&limit=100"
response=requests.get(url,headers=headers)
df=pd.DataFrame(response.json())
df['time']=pd.to_datetime(df['time'],unit='ms')
df=df[['time','open','low','close','volume']]
df=df.sort_values('time').reset_index(drop=True)
print(df.head(10))
print(df.shape)