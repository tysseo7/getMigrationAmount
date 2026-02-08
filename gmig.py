#import v3_11 as v3
import sys
import re
import json
import requests
import datetime
import time

#args = sys.argv
#s_com=args[0]
#s_com=re.sub('.py$','',s_com)

#a="GDVWOYCULBEYT7TKGZKAO5R4HDOL3MNTJLB2MXZ76CQNUF6KN4HHHMAW" #seo
#l=v3.getPaymentsForOneAdr(a,0)


URLH="https://api.mainnet.minepi.com"

def gapi(url):
    session = requests.Session()
    #dd = session.get(url, timeout=10)
    #jd = json.loads(dd.text)
    #return jd

    max_retries=5
    backoff=2
    for i in range(max_retries):
      try:
        session = requests.Session()
        #dd = session.get(url, timeout=(5, 15))
        dd = session.get(url, timeout=(10, 30))
        dd.raise_for_status()
        jd = json.loads(dd.text)
        return jd
      except requests.exceptions.RequestException as e:
        print(f"[Warning] {url} failed: {e} (retry {i+1}/{max_retries})")
        #time.sleep(backoff * (i + 1))
        time.sleep(backoff * (i + 1)**2)
    print(f"[Error] Giving up on {url}")
    exit()

def api_le(l):
    url="https://api.mainnet.minepi.com/ledgers/" + str(l) + "/effects?limit=200&order=desc"
    session = requests.Session()
    dd = session.get(url, timeout=10)
    jd = json.loads(dd.text)
    return jd

ledger=25058557 #2/25 am 8:05 japan time (UTC+9)



#ld=v3.l2dict2( ledger )
#print(type(ld))
#json_data = json.dumps(ld, indent=2)
#print(json_data)

#ld = api_le(ledger)
#print(json.dumps(ld, indent=2))

ua="https://api.mainnet.minepi.com/effects?order=desc&cursor=107556632610738177-1&limit=200"
#ua="https://api.mainnet.minepi.com/ledgers/25042480/effects?order=desc"

nl=ledger
ni=100000


for nn in range(nl,nl-ni,-1):
  ua= URLH + "/ledgers/" + str(nn) + "/effects?order=desc&limit=200"
  dd=gapi(ua)
  #print(json.dumps(dd, indent=2))
  #print(f"################ {nn} #################")

  ii=0
  ldd=dd['_embedded']['records']
  for d in ldd:
    if d['type_i'] == 51 :
      if 'predicate' in d:
        if 'not' in d['predicate']:
          if 'rel_before' in d['predicate']['not']:
            # type_i[+1] or type_i[+2] == 10
            dop=gapi( d['_links']['operation']['href'] )
            a_sp=dop['sponsor']
            a_ac=d['account']
            if a_sp != a_ac:
              f_mig=1
            else:
              f_mig=0
            print(f"# sponsor,{a_sp}")
            print(f"# account,{a_ac}")
            print(f"ledger,{nn},amount,{d['amount']},{d['created_at']},f_mig,{f_mig}")

    ii+=1


