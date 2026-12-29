"""Original offline evidence fixture, no live operation."""
import json
from pathlib import Path
ALPHABET="qpzry9x8gf2tvdw0s3jn54khce6mua7l"
GEN=(0x3b6a57b2,0x26508e6d,0x1ea119fa,0x3d4233dd,0x2a1462b3)
def decode_public(s):
    if not isinstance(s,str) or len(s)>5000 or not s.isascii() or (s!=s.lower() and s!=s.upper()):
        return None
    hrp,sep,data=s.lower().rpartition("1")
    if not sep or hrp not in ("npub","nprofile") or len(data)<6 or any(k not in ALPHABET for k in data):
        return None
    nums=[ALPHABET.index(k) for k in data]
    register=1
    for symbol in [ord(k)//32 for k in hrp]+[0]+[ord(k)%32 for k in hrp]+nums:
        head=register//(2**25)
        register=((register%(2**25))*32)^symbol
        for bit,constant in enumerate(GEN):
            if head & (1<<bit):
                register ^= constant
    if register!=1:
        return None
    bits="".join(format(n,"05b") for n in nums[:-6])
    whole=len(bits)//8*8
    if len(bits)-whole>=5 or "1" in bits[whole:]:
        return None
    raw=bytes(int(bits[j:j+8],2) for j in range(0,whole,8))
    if hrp=="npub":
        return [hrp,raw.hex(),[]] if len(raw)==32 else None
    pos=0
    identity=[]
    relays=[]
    while pos<len(raw):
        if pos+2>len(raw):
            return None
        typ,length=raw[pos:pos+2]
        pos+=2
        if pos+length>len(raw):
            return None
        value=raw[pos:pos+length]
        pos+=length
        if typ==0:
            identity.append(value)
        elif typ==1:
            if not value.isascii():
                return None
            relays.append(value.decode("ascii"))
    if len(identity)!=1 or len(identity[0])!=32:
        return None
    return [hrp,identity[0].hex(),relays]
def evaluate(r):
    return decode_public(r["input"])

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_public_bech32_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
