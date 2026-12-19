# Voice batch 12: content words for "Listen and spell". Run from repo root: python tools/make_audio12.py
import asyncio, os, edge_tts
VOICE="en-US-AnaNeural"; RATE="-5%"; OUT="assets/audio"
WORDS=["run","jump","swim","sit","read","kick","catch","hug","hot","cold","red","blue","green","pink","yes","no","hop","clap","sing","walk","stop","help","good","bad","happy","sad","fast","slow","new","old","fun"]
def spell(w): return f"{w.capitalize()}! " + ", ".join(c.upper() for c in w) + f". {w.capitalize()}!"
jobs=[]
for w in WORDS:
    jobs.append((f"w_{w}", w + "."))      # existing files are skipped
    jobs.append((f"s_{w}", spell(w)))
async def one(name,text,sem):
    path=f"{OUT}/{name}.mp3"
    if os.path.exists(path) and os.path.getsize(path)>500: return
    async with sem:
        for _ in range(3):
            try: await edge_tts.Communicate(text,VOICE,rate=RATE).save(path); return
            except Exception: await asyncio.sleep(2)
        print("FAILED",name)
async def main():
    os.makedirs(OUT,exist_ok=True); sem=asyncio.Semaphore(6); await asyncio.gather(*(one(n,t,sem) for n,t in jobs)); print("done",len(jobs))
asyncio.run(main())
