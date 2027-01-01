"""DEMONSTRATION ONLY; never import into application authentication or production.
SPDX-License-Identifier: CC0-1.0
Source: BIP340 contributors, pinned 79c931ea252c154f3afee2e2ca2c174f329e97cc,
https://github.com/bitcoin/bips/blob/79c931ea252c154f3afee2e2ca2c174f329e97cc/bip-0340/reference.py
BIP offers reference code and vectors under CC0-1.0, BSD-2-Clause or MIT.
Extracted verification-only functions; removed keygen/signing/debug, added offline runner.
Naive, inefficient, non-constant time; not audited or production-safe.
"""
from typing import Tuple, Optional
import hashlib
from pathlib import Path
import json
p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

# Points are tuples of X and Y coordinates and the point at infinity is
# represented by the None keyword.
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798, 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)

Point = Tuple[int, int]

# This implementation can be sped up by storing the midstate after hashing
# tag_hash instead of rehashing it all the time.
def tagged_hash(tag: str, msg: bytes) -> bytes:
    tag_hash = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(tag_hash + tag_hash + msg).digest()

def is_infinite(P: Optional[Point]) -> bool:
    return P is None

def x(P: Point) -> int:
    assert not is_infinite(P)
    return P[0]

def y(P: Point) -> int:
    assert not is_infinite(P)
    return P[1]

def point_add(P1: Optional[Point], P2: Optional[Point]) -> Optional[Point]:
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    if (x(P1) == x(P2)) and (y(P1) != y(P2)):
        return None
    if P1 == P2:
        lam = (3 * x(P1) * x(P1) * pow(2 * y(P1), p - 2, p)) % p
    else:
        lam = ((y(P2) - y(P1)) * pow(x(P2) - x(P1), p - 2, p)) % p
    x3 = (lam * lam - x(P1) - x(P2)) % p
    return (x3, (lam * (x(P1) - x3) - y(P1)) % p)

def point_mul(P: Optional[Point], n: int) -> Optional[Point]:
    R = None
    for i in range(256):
        if (n >> i) & 1:
            R = point_add(R, P)
        P = point_add(P, P)
    return R

def lift_x(x: int) -> Optional[Point]:
    if x >= p:
        return None
    y_sq = (pow(x, 3, p) + 7) % p
    y = pow(y_sq, (p + 1) // 4, p)
    if pow(y, 2, p) != y_sq:
        return None
    return (x, y if y & 1 == 0 else p-y)

def int_from_bytes(b: bytes) -> int:
    return int.from_bytes(b, byteorder="big")

def hash_sha256(b: bytes) -> bytes:
    return hashlib.sha256(b).digest()

def has_even_y(P: Point) -> bool:
    assert not is_infinite(P)
    return y(P) % 2 == 0


def schnorr_verify(msg: bytes, pubkey: bytes, sig: bytes) -> bool:
    if len(pubkey) != 32:
        raise ValueError('The public key must be a 32-byte array.')
    if len(sig) != 64:
        raise ValueError('The signature must be a 64-byte array.')
    P = lift_x(int_from_bytes(pubkey))
    r = int_from_bytes(sig[0:32])
    s = int_from_bytes(sig[32:64])
    if (P is None) or (r >= p) or (s >= n):
        return False
    e = int_from_bytes(tagged_hash("BIP0340/challenge", sig[0:32] + pubkey + msg)) % n
    R = point_add(point_mul(G, s), point_mul(P, n - e))
    if (R is None) or (not has_even_y(R)) or (x(R) != r):
        return False
    return True


BASE=Path(__file__).resolve().parents[1]/'research/architecture'
def run_vectors(data):
    counts={'bip340_positive':0,'bip340_negative':0,'nostr_message_length_subset':0,'shape_pass_but_expected_negative':0}
    for v in data['vectors']:
        pk=bytes.fromhex(v['pubkey_hex']); msg=bytes.fromhex(v['message_hex']); sig=bytes.fromhex(v['signature_hex'])
        result=schnorr_verify(msg,pk,sig)
        if result is not v['expected']:raise ValueError('BIP340 vector mismatch '+str(v['index']))
        counts['bip340_positive' if result else 'bip340_negative']+=1
        if len(msg)==32:
            counts['nostr_message_length_subset']+=1
            if len(pk)==32 and len(sig)==64 and not result:
                counts['shape_pass_but_expected_negative']+=1
    if counts!=data['expected']:raise ValueError('vector totals mismatch')
    return {'verified_public_vectors':len(data['vectors']),'counts':counts,'live_authentications':0,'signed_events':0}
if __name__=='__main__':
    print(json.dumps(run_vectors(json.loads((BASE/'bip340_public_verification_vectors.json').read_text())),indent=2))
