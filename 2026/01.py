fd = open('01_input', 'r')

values = [int(line.strip()) for line in fd.readlines()]

count = {}
for v in values:
    if v not in count:
        count[v] = 0
    count[v] += 1

count_rev = {}
for k, v in count.items():
    if v not in count_rev:
        count_rev[v] = []
    count_rev[v].append(k)

count_n = list(reversed(sorted([k for k, v in count_rev.items()])))

max = 3
i = 0
res = 1
for n in count_n:
    for v in count_rev[n]:
        res *= v
        i += 1
    if i >= 3:
        break

print(res)
assert res == 57062816

count_n = list(reversed(count_n))

i = 0
res = 1
for n in count_n:
    for v in count_rev[n]:
        res *= v
        i += 1
    if i >= 3:
        break

print(res)
assert res == 163021374
