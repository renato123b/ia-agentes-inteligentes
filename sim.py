 
import argparse
import os
import csv
import json
import random
from env import Environment
from agents import RandomAgent, SimpleReflexAgent

def run_episode(agent, env, steps=200):
    performance = 0
    cleaned_total = 0
    logs = []

    for _ in range(steps):
        percept = env.get_percept()
        action = agent.program(percept)
        info = env.step(action)
        performance += info["reward"] - info["cost"]
        cleaned_total += info["cleaned"]
        logs.append({
            "t": info["time"],
            "action": info["action"],
            "x": info["x"],
            "y": info["y"],
            "reward": info["reward"],
            "cost": info["cost"],
            "perf_cumulative": performance,
            "cleaned_cumulative": cleaned_total,
            "dirt_total": env.dirt_count(),
        })
    return performance, cleaned_total, logs

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--w", type=int, default=10)
    parser.add_argument("--h", type=int, default=5)
    parser.add_argument("--steps", type=int, default=200)
    parser.add_argument("--dirt", type=float, default=0.3)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    rng = random.Random(args.seed)

    artefatos_dir = os.path.join(".", "artefatos")
    os.makedirs(artefatos_dir, exist_ok=True)

    env1 = Environment(args.w, args.h, args.dirt, args.seed)
    agent1 = RandomAgent(rng)
    perf1, cleaned1, logs1 = run_episode(agent1, env1, steps=args.steps)

    env2 = Environment(args.w, args.h, args.dirt, args.seed)
    agent2 = SimpleReflexAgent(args.w, args.h)
    perf2, cleaned2, logs2 = run_episode(agent2, env2, steps=args.steps)

    def save_log(filename, rows):
        path = os.path.join(artefatos_dir, filename)
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        return path

    save_log("log_random.csv", logs1)
    save_log("log_reflex.csv", logs2)

    resumo = {
        "params": vars(args),
        "results": {
            "RandomAgent": {"performance": perf1, "cleaned": cleaned1},
            "SimpleReflexAgent": {"performance": perf2, "cleaned": cleaned2}
        }
    }
    with open(os.path.join(artefatos_dir, "resumo.json"), "w", encoding="utf-8") as f:
        json.dump(resumo, f, indent=2, ensure_ascii=False)

    print("=== RESULTADOS ===")
    print(json.dumps(resumo, indent=2, ensure_ascii=False))
    print(f"Arquivos gerados em: {artefatos_dir}")

if __name__ == "__main__":
    main()
