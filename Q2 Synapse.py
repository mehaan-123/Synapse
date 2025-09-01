def earliest_lumos_step(runes: str) -> int:
    need = set("lumos")
    print(need)
    have = {c: 0 for c in need}

    for i, ch in enumerate(runes,start=1):
        c = ch.lower()
        if c in have:
            have[c] += 1
            if all(have[x] > 0 for x in need):
                return i
    return -1

s = input("Enter the runes in order:").strip()
print(earliest_lumos_step(s))
