"""Assign tasks to two teams while minimizing the accumulated time penalty.

Sample input (values are defined in the program): durations = [2, 1, 3], penalties = [4, 2, 1]
Sample output: state tables are printed after each task, ending with minimum penalty 14.
Time: O(N * sum(D)); space: O(sum(D))
"""


def min_penalty(durations, penalties):
    total_duration = sum(durations)
    infinity = 2**63 - 1
    dp = [infinity] * (total_duration + 1)
    dp[0] = 0
    prefix_sum = 0

    for index, (duration, penalty) in enumerate(zip(durations, penalties)):
        print(index, "dp: ", dp)
        new_dp = [infinity] * (total_duration + 1)
        for time_a in range(prefix_sum + 1):
            if dp[time_a] == infinity:
                continue
            time_b = prefix_sum - time_a

            # Assign the task to team A.
            new_time_a = time_a + duration
            cost_a = dp[time_a] + (time_a + duration) * penalty
            new_dp[new_time_a] = min(new_dp[new_time_a], cost_a)

            # Assign the task to team B.
            cost_b = dp[time_a] + (time_b + duration) * penalty
            new_dp[time_a] = min(new_dp[time_a], cost_b)

        print(index, "newdp: ", new_dp)
        dp = new_dp
        prefix_sum += duration
    return min(dp)


def main():
    durations = [2, 1, 3]
    penalties = [4, 2, 1]
    print(min_penalty(durations, penalties))


if __name__ == "__main__":
    main()
