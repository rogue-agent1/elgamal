#!/usr/bin/env python3
"""elgamal - ElGamal encryption demonstration."""
import sys, random
def gen_prime(bits=16):
    while True:
        n = random.getrandbits(bits) | (1 << (bits-1)) | 1
        if all(n % p for p in range(2, min(n, 1000))): return n
def keygen(bits=16):
    p = gen_prime(bits); g = random.randint(2, p-2)
    x = random.randint(2, p-2); h = pow(g, x, p)
    return (p, g, h), x
def encrypt(pub, msg):
    p, g, h = pub; y = random.randint(2, p-2)
    c1 = pow(g, y, p); s = pow(h, y, p); c2 = (msg * s) % p
    return c1, c2
def decrypt(pub, priv, c1, c2):
    p = pub[0]; s = pow(c1, priv, p)
    return (c2 * pow(s, p-2, p)) % p
if __name__ == "__main__":
    msg = int(sys.argv[1]) if len(sys.argv) > 1 else 42
    pub, priv = keygen(); c1, c2 = encrypt(pub, msg); dec = decrypt(pub, priv, c1, c2)
    print(f"Public: p={pub[0]}, g={pub[1]}, h={pub[2]}")
    print(f"Message: {msg} → Cipher: ({c1}, {c2}) → Decrypted: {dec}")
