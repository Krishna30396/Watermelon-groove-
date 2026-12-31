# Makes the two pink-hero pictures from hero-pictures.md. The key is read from the environment, never written here
import os,sys,json,base64,urllib.request,concurrent.futures as cf
D=os.path.dirname(os.path.abspath(__file__)); K=os.environ['GEMINI_API_KEY']
def gen(name,prompt,ratio='1:1',size='4K',src=None):
    parts=[{'text':prompt}]
    if src: parts.append({'inlineData':{'mimeType':'image/png','data':base64.b64encode(open(src,'rb').read()).decode()}})
    body={'contents':[{'parts':parts}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':ratio,'imageSize':size}}}
    r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent',json.dumps(body).encode(),{'Content-Type':'application/json','x-goog-api-key':K})
    try: d=json.load(urllib.request.urlopen(r,timeout=400))
    except urllib.error.HTTPError as e: return name+' HTTP %s %s'%(e.code,e.read()[:300])
    except Exception as e: return name+' '+repr(e)
    for p in d.get('candidates',[{}])[0].get('content',{}).get('parts',[]):
        if 'inlineData' in p and not p.get('thought'):
            m=p['inlineData']['mimeType']; f=os.path.join(D,name+('.png' if 'png' in m else '.jpg')); open(f,'wb').write(base64.b64decode(p['inlineData']['data'])); return name+' ok '+f
    return name+' none '+json.dumps(d)[:300]
def run(jobs):
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda j:gen(**j),jobs): print(r)
