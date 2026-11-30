# Voice batch 11: Train Station names + arrival line. Run from repo root: python tools/make_audio11.py
import asyncio, os, edge_tts
VOICE="en-US-AnaNeural"; RATE="-5%"; OUT="assets/audio"
T={"steam":"Steam train!","bullet":"Bullet train!","diesel":"Diesel train!","freight":"Freight train!","passenger":"Passenger train!","subway":"Subway!","tram":"Tram!","monorail":"Monorail!","gondola":"Cable car!","maglev":"Floating train!","toytrain":"Toy train!","circus":"Circus train!","xmastrain":"Christmas train!","minecart":"Mine train!","handcar":"Hand car!","snowplow":"Snow train!"}
jobs=[(f"train_{k}",v) for k,v in T.items()]+[("p_hatched_train","A new train is here!"),("p_hundred","hundred")]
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
