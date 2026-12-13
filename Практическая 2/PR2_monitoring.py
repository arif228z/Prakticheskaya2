
measurements = 0
incidents = 0
current_series = 0
max_series = 0

while True:
    value = int(input("Загрузка процессора (%): "))

    if value == -1:
        break

    if value < 0 or value > 100:
        continue

    measurements += 1

    if value >= 80:
        current_series += 1
        max_series = max(max_series, current_series)
    else:
        if current_series >= 3:
            incidents += 1
        current_series = 0


if current_series >= 3:
    incidents += 1

print("\nКоличество измерений:", measurements)
print("Инцидентов перегрузки:", incidents)
print("Самая длинная серия высокой нагрузки:", max_series)
