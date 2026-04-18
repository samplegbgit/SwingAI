from collections import defaultdict

def analyze_shots(data):
    shot_stats = defaultdict(list)

    for shot, runs in data:
        shot_stats[shot].append(int(runs))

    print("\n--- Shot Analysis ---\n")

    for shot, runs in shot_stats.items():
        avg = sum(runs) / len(runs)
        print(f"{shot}: Avg Runs = {round(avg,2)} | Total = {sum(runs)}")

    best_shot = max(shot_stats, key=lambda s: sum(shot_stats[s]))
    print("\nBest Shot:", best_shot)