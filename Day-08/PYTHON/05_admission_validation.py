valid = 0
invalid = 0
high_score = 0
total = 0

for i in range(1, 11):
    percentile = float(input(f"Student {i} percentile: "))

    if 0 <= percentile <= 100:
        valid += 1
        total += percentile

        if percentile >= 90:
            high_score += 1
    else:
        invalid += 1

print("Valid Records:", valid)
print("Invalid Records:", invalid)
print("High Scoring Students:", high_score)

if valid > 0:
    print("Average Percentile:", round(total / valid, 2))
else:
    print("No valid records")
