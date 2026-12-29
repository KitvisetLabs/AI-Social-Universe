"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_public_bech32_review import decode_public, ALPHABET, GEN
# 32 bytes of an explicitly public test marker, never a key for signing.
PUBLIC=bytes(range(32))
def public_profile(raw):
    hrp="nprofile"
    bits="".join(format(n,"08b") for n in raw)
    bits+="0"*((5-len(bits)%5)%5)
    data=[int(bits[j:j+5],2) for j in range(0,len(bits),5)]
    reg=1
    for value in [ord(c)//32 for c in hrp]+[0]+[ord(c)%32 for c in hrp]+data+[0]*6:
        head=reg>>25
        reg=((reg&0x1ffffff)<<5)^value
        for b,g in enumerate(GEN):
            if head&(1<<b):
                reg^=g
    reg^=1
    check=[(reg>>shift)&31 for shift in (25,20,15,10,5,0)]
    return hrp+"1"+"".join(ALPHABET[v] for v in data+check)
def evaluate(r):
    base=bytes([0,32])+PUBLIC
    relay=b"wss://example.invalid"
    cases={"base":base,"unknown":base+bytes([254,2,4,5]),"duplicate":base+base,"truncated":base+bytes([1,4,1]),"short":bytes([0,31])+PUBLIC[:31],"nonascii":base+bytes([1,1,255]),"absent":bytes([1,len(relay)])+relay}
    result=decode_public(public_profile(cases[r["mut"]]))
    return "preserves_public_shape" if result==["nprofile",PUBLIC.hex(),[]] else "reject"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_public_tlv_mutation_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
