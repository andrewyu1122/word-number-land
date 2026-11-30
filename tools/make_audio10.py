# Voice batch 10: Car City names + arrival line. Run from repo root: python tools/make_audio10.py
import asyncio, os, edge_tts
VOICE="en-US-AnaNeural"; RATE="-5%"; OUT="assets/audio"
C={"racer":"Race car!","police":"Police car!","firetruck":"Fire truck!","ambulancec":"Ambulance!","schoolbus":"School bus!","taxic":"Taxi!","dumptruck":"Dump truck!","excavator":"Digger!","mixer":"Cement mixer!","monster":"Monster truck!","icecream":"Ice cream truck!","garbage":"Garbage truck!","towtruck":"Tow truck!","motorbike":"Motorbike!","chopper":"Helicopter!","plane":"Airplane!"}
jobs=[(f"car_{k}",v) for k,v in C.items()]+[("p_hatched_car","A new car is here!")]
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
