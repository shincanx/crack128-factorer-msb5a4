import os
from math import gcd, isqrt

# Odd primes up to 1000, used to split the small-factor gcd below.
ODD_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,
    71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139,
    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223,
    227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293,
    307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383,
    389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463,
    467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 557, 563, 569,
    571, 577, 587, 593, 599, 601, 607, 613, 617, 619, 631, 641, 643, 647,
    653, 659, 661, 673, 677, 683, 691, 701, 709, 719, 727, 733, 739, 743,
    751, 757, 761, 769, 773, 787, 797, 809, 811, 821, 823, 827, 829, 839,
    853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941,
    947, 953, 967, 971, 977, 983, 991, 997,
)

# Product of every prime <= 10000 (the primorial), as a constant so each
# run skips rebuilding it: gcd(n, PRIMORIAL) is batch trial division.
PRIMORIAL = 0x1dcf29f2b1860c4bea4dfa821fc7e38f0beed4d59b3408ff58c66bb21b2c758c7f7e2075a5011bd8244e7e056f5a74c244cbbd11a995980395503d3b2f143911e6c9573e8c385322a64ba44059905202ab85661ec426b084b4353d3f9cd3f69d5039256a9e18dd4ee79144d354c0f3552577defab15b11ab1b1b1b2e354d97d433ef6b5b658a6f67093fe0d07594b978c0a3feb900816da9117b72fcf798114365311acba13bd5e3b4b0727bb0b1af41cae11777e2dd1999fda0e9963a42a43566e4e51988673942a699a1d28f910c105b2e8554da9a54a07bc691fc5a5a073dee773d30645958644cc509ba78c6f3ecc4214e6871728f26ba5f9815d57acac2ea80c90ddcb85a7623dcfb9de3f86f52a254fcc35bc590b60d7b7c042fc18d706124b19e9ce36350140758df8781b499fa96fb415fa9bb07d3bb3f9f403bf615a9b872b25648d19cdea9fc929d9f4a56914496d5c8629c969b468e8ac6d196fcfe1286f8877afd579d6aa3a4f8cf056a8158753578a21a49a4af92df820233831b6fe2b14e765c863c0de31f7f9343bc80c8c4a2f0b81c8d1a0f300c3b2cb1e60771d93a6066a3e953afe74c13e2bce8c81a90e26f8c02fd62e97cb6d6aee8368a0160cc430d4f06ad38f72d213b2d0571f6b6d0536de7c96906784213ccc29fd7f66c09518def64216d08aa9233495148ec6aa35d6be8e03dae39a7cbc3fdf18dad8254f0e30c3c6bd950e1348ca870d0892f3307a1ebd0bf5203f1408327e7ac7ef60e9eafb6b06c4049f76028af618d0996c27d24bff070059ea2601751ef26219e6692754d23f8a2689bfc16b49ac73b5cdbc3a7e5b75f0b035b187541f960b0362196b2d4087b8d2dad1210b042abdc00c098274ef91e3061c78af54081c6d619515c68e0f1db37ecdaba44b6a8381014f7b9dd2215c907a2428e85fe558f8a88a4bd8a89ca70398cc1192326717eb51056b18c4e6b1136a5e439e1e160e8138326d57608edae1d3625d80a4f66848b71a7f54c626efd2a725aaa977fb6d597c563901bcb577bca18f7521f96cf30343e46cd0e98f561d17981117223dd110136530b3c1676cf144ad6e70dcf14cc1c5ff8b89978b54d394d77e42d8301415c650c53d7d897488d5364dfdae96a73907dcaa3650b36e75f6932f9b674202ea6a6ab3cc40e883aea56d4dcd31d5ee368da9bca70b27d1b94ede3971c446950bf80e6504a9de7dd826f6d2be7c121910724fbc8ece9633bb916252089ce7201db5ba954623ecdab08ddf5e9950544514254918dc2a49c567b42db698ea7c2494e1b321851eac1618642d5d02d54729393824355f2b44193ff173ebd181ebae4646d033a00ce65fcadaefee0d621ea9af6d0ee374bed57d3c2924b8887008a4d4b04890079044cb932dce5b079845f2d6e9a3ecdc42602d5a25ce9268b32c8541fa322a8d8bf5a76795a72f29b8dd9d34b0c0cee332ac9115831264b59dbbd32a087df61f085f4cfad765341410e11d5bce76a4430a6a789facc1bfb46dc5412e1fad589c491e0ba4be2f295685af2afcd6d8d49f804aa8bb585dc3d34da2f9d5857134567438d0ab4e62f254c40eab21274931344e6d31c608a4060ef2b6da6e0966ff163b5d26f1f69bea023ac2c1607879baddb116e92ea6cd4ff9376b42ff09c3110f8f7893eb5def1e9cfa8e688070c78178fdb719774d00287afb693ac06596162b41a5bec947ebb13fe1f54fa2c8212d73b46ec39987fa5269a2ce5132fc10a42a75c799499c9590503c00939c305f3fa0e744071dfad63e01c66ee82921f91dd0abaa60bb95507ce8b777053578f392b02d4f8bea970907ab229152dc98112840808c16a27140cb2dc9544ea2fc015c6e99c3fe31b76a218932958fff4e35df3590fb4086ce054c212a4c4f521428fc79b877268490dd1b5f833561ecd9b623723d4f30b488bd1908e81cf571484d7e9c28c472c15d8144efe1332c5beb3f5e10d573e8c0fd15ea1fde15f728ff39f92af4c6e56520f5d45cff480f07b430574813a8cab73d8608a962a8b48e71bc6a0059cff41f1438524da8beb07b0ed4e07ab32e3b00f362d2991f6b7db8c6029f07bb62728391310bb906e2feff20b67612c444f1ec641f42477d4f12a3f87042f00262ef637a96c465c1d32951cf44349a794f66395ebcbc46ec40381f8f3a8605741f3c7849d469e51983a9d09e9dca379d7f4105abb2906342d3fbb7b3a68fa4d6db0ff83efac965af7720b7949c3eb52dd2654165f1430955a0f540dc7b79d3dc2112af74004a7a856ee3d854446f3a4d594ec22486745cd1fbc9f4e36827b491bd9452971d780dc37a8590f2efb03619f7df79497aeb8ef8d1d7af0f576758004d9aa573a5d6571a57097741d4e552c46dec2a4ef0660b7471957fc4da8a780ab3e401eeac9e79a4ef2f72098f16129affdd72db08e38af3a2ee0fcca56242b11d5cf8a76bc1b9ac4c518dde57fb8c53680e0099eb459196197104a4d2649ecf35166


def is_prime(n):
    # Deterministic Miller-Rabin for n < 2**64.  n is odd and > 1 here.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 1373653:
        bases = (2, 3)
    elif n < 25326001:
        bases = (2, 3, 5)
    elif n < 3215031751:
        bases = (2, 3, 5, 7)
    elif n < 1000000000000:
        bases = (2, 3, 5, 7, 11)
    elif n < 300000000000000:
        bases = (2, 3, 5, 7, 11, 13, 17)
    else:
        # Seven bases known to decide every integer below 2**64.
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def pollard(n):
    # Pollard's rho with Brent's cycle search and batched gcd.
    # n is odd, composite, and not a prime power handled by the caller.
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        m = 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                lim = m if r - k > m else r - k
                # Accumulate the difference product unreduced in blocks
                # of 16 (q stays under ~1000 bits), then reduce once:
                # fewer modular reductions in the hot loop.
                while lim >= 16:
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    q %= n
                    lim -= 16
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def factor_into(n, out):
    # Append the prime factors of odd n (no factor <= 10000 unless n itself
    # is such a prime, which the caller has already removed) to out.
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        if is_prime(m):
            out.append(m)
            continue
        # Cube of a prime (or of a composite): the only other prime power
        # whose base can exceed the trial bound within 2**62.
        r = round(m ** (1.0 / 3.0))
        while (r + 1) * (r + 1) * (r + 1) <= m:
            r += 1
        while r * r * r > m:
            r -= 1
        if r * r * r == m:
            stack.append(r)
            stack.append(r)
            stack.append(r)
            continue
        d = pollard(m)
        stack.append(d)
        stack.append(m // d)


def factor(x):
    res = []
    n = x
    if n % 2 == 0:
        tz = (n & -n).bit_length() - 1
        res = [2] * tz
        n >>= tz
        if n == 1:
            return res
    # One C-level gcd against the primorial of the primes <= 10000 finds
    # every distinct small prime factor at once (batch trial division).
    g = gcd(n, PRIMORIAL)
    if g > 1:
        gg = g
        small = []
        for p in ODD_PRIMES:
            if gg == 1 or p > 1000 or p * p > gg:
                break
            if gg % p == 0:
                small.append(p)
                gg //= p
        if gg > 1:
            if gg <= 1000000:
                # The trial loop stopped because p * p > gg: gg is prime.
                small.append(gg)
            else:
                # Product of distinct primes in (1000, 10000]: split it
                # with the generic routine and keep each prime once.
                tmp = []
                factor_into(gg, tmp)
                small.extend(set(tmp))
        for p in small:
            while n % p == 0:
                res.append(p)
                n //= p
        if n == 1:
            res.sort()
            return res
    factor_into(n, res)
    res.sort()
    return res


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = [int(tok) for tok in data[1:]]
    cache = {}
    lines = []
    for x in nums:
        line = cache.get(x)
        if line is None:
            line = " ".join(map(str, factor(x)))
            cache[x] = line
        lines.append(line)
    out_name = os.path.basename(name)[:-3] + ".out"
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), out_name), "w") as f:
        f.write("\n".join(lines))
        f.write("\n")


if __name__ == "__main__":
    main()
