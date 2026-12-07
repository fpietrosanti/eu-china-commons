#!/usr/bin/env python3
"""LLM panel runner: sends one prompt file (protocols/llm-panel/<task>-<lang>.txt) to each logged-in chat service in the shared Chrome
(CDP 127.0.0.1:9223), one fresh chat each, sequentially, 60 s apart. Usage: panel_run.py <task> chatgpt,qwen,... en,zh
Saves the conversation (without the sidebar; account names and emails redacted) to reviews/llm-panel/<date>-<task>/ and logs it in data/llm-runs.tsv."""
import subprocess,sys,time,os,datetime
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.dirname(os.path.dirname(HERE))
SC=HERE
RAW=os.path.expanduser('~/llm-panel-raw')  # raw page text includes the logged-in user's sidebar: never inside the repo
task=sys.argv[1]; services=sys.argv[2].split(','); langs=sys.argv[3].split(',')
URL={'chatgpt':'https://chatgpt.com/?temporary-chat=true','gemini':'https://gemini.google.com/app','qwen':'https://chat.qwen.ai/','kimi':'https://www.kimi.ai/','zai':'https://chat.z.ai/','grok':'https://grok.com/','mistral':'https://chat.mistral.ai/chat','deepseek':'https://chat.deepseek.com/'}
NAME={'chatgpt':'ChatGPT (web, temporary chat)','gemini':'Gemini (web)','qwen':'Qwen (web)','kimi':'Kimi (web)','zai':'GLM via Z.ai (web, free)','grok':'Grok (web)','mistral':'Mistral Le Chat (web)','deepseek':'DeepSeek (web)'}
TOGGLES={'deepseek':'Search'}  # switches that must be on: web search
today=datetime.date.today().isoformat()
out=f'{REPO}/reviews/llm-panel/{today}-{task}'; os.makedirs(out,exist_ok=True); os.makedirs(RAW,exist_ok=True)
for lang in langs:
    pf=f'{REPO}/protocols/llm-panel/{task}-{lang}.txt'; prompt=open(pf,encoding='utf8').read().strip()
    key=prompt.split('\n')[0][:40]
    for sv in services:
        raw=f'{RAW}/{today}-{task}-{sv}-{lang}.raw.txt'
        env=dict(os.environ); env['ENSURE_ON']=TOGGLES.get(sv,'')
        r=subprocess.run(['node',HERE+'/cdp_chat.js',URL[sv],pf,raw,'480'],capture_output=True,text=True,cwd=SC,env=env)
        print(sv,lang,r.stdout.strip()[-80:],r.stderr.strip()[-120:],flush=True)
        if not os.path.exists(raw): time.sleep(30); continue
        t=open(raw,encoding='utf8').read(); href,_,body=t.partition('\n')
        i=body.find(key)
        if i<0: print('  prompt not found in page text; not saved to repo',flush=True)
        else:
            ans=body[i:]
            import re
            ans='\n'.join(l for l in ans.split('\n') if not re.search(r'GLS Latina|EmployItaly|euchina|infosecurity',l,re.I))
            ans=re.sub(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}','[email]',ans)
            f=f'{out}/{sv}-{lang}.md'
            open(f,'w',encoding='utf8').write(f'# {NAME[sv]} — {lang.upper()} — {today}\n\nPrompt file: protocols/llm-panel/{task}-{lang}.txt\nPage: {href.split("?")[0]}\nLevel D: model output, not a source. Page text as captured (UI labels included).\n\n---\n\n{ans}\n')
            with open(f'{REPO}/data/llm-runs.tsv','a',encoding='utf8') as g:
                g.write(f'{today}\t{NAME[sv]}\t{URL[sv].split("/")[2]}\tdefault\tpilot {task} ({lang})\tprotocols/llm-panel/{task}-{lang}.txt\treviews/llm-panel/{today}-{task}/{sv}-{lang}.md\t{len(ans)} chars captured\n')
        time.sleep(60)
print('DONE',flush=True)
