# CodeChef | Practice makes us perfect - PRACTICEPERF
# https://www.codechef.com/problems/PRACTICEPERF
# Q. Given four weekly counts, how many weeks had at least ten solved problems?
# Hint - Read four integers from one line. A week with exactly ten problems also counts.
# Submit the full script on CodeChef.
#
# Sample input
# 8 10 13 7
# Expected output
# 2

def weeks_on_target(counts):
    weeks = 0
    for count in counts:
        if count >= 10:
            weeks += 1
    return weeks


if __name__ == "__main__":
    counts = list(map(int, input().split()))
    print(weeks_on_target(counts))
