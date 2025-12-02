with open("01_input") as fd:
    rotations = [
        [1 if line[0] == "R" else -1, int(line.strip()[1:])] for line in fd.readlines()
    ]

position = 50
on_zero = 0
for direction, count in rotations:
    delta = direction * count
    position = (position + delta) % 100
    if position == 0:
        on_zero = on_zero + 1


print(on_zero)

position = 50
total_on_zero = 0
for direction, count in rotations:
    delta = direction * count
    rel_position = position + delta
    initial_position = position
    position = rel_position % 100

    if rel_position > -100 and rel_position < 0 and initial_position <= 0:
        on_zero = 0
    else:
        on_zero = abs(rel_position // 100)

    if position == 0 and on_zero == 0:
        on_zero = 1

    total_on_zero += on_zero
    print(direction, count, position, on_zero, delta, total_on_zero)


print(total_on_zero)
