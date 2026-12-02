"""Standalone runner to watch or evaluate the trained MADDPG Tennis agents."""

import argparse
import os
import sys
import urllib.request
import zipfile
import numpy as np
import torch

from unityagents import UnityEnvironment
from maddpg_agent import Agent

TENNIS_WIN64_URL = "https://s3-us-west-1.amazonaws.com/udacity-drlnd/P3/Tennis/Tennis_Windows_x86_64.zip"


def find_tennis_executable() -> str:
    candidates = [
        os.path.join("Tennis_Windows_x86_64", "Tennis.exe"),
        "Tennis.exe",
        os.path.join("Tennis_Linux", "Tennis.x86_64"),
        os.path.join("Tennis_Linux_NoVis", "Tennis.x86_64"),
        "Tennis.app",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path

    if sys.platform == "win32":
        zip_path = "Tennis_Windows_x86_64.zip"
        print(f"Downloading Unity Tennis environment from {TENNIS_WIN64_URL} ...")
        urllib.request.urlretrieve(TENNIS_WIN64_URL, zip_path)
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(".")
        os.remove(zip_path)
        exe_path = os.path.join("Tennis_Windows_x86_64", "Tennis.exe")
        if os.path.exists(exe_path):
            return exe_path

    raise FileNotFoundError(
        "Unity Tennis environment not found. Expected 'Tennis_Windows_x86_64/Tennis.exe' or 'Tennis.exe'."
    )


def load_level_weights(level: int, agent_1: Agent, agent_2: Agent) -> None:
    level_files = {
        1: ("score_01_player_1_checkpoint_actor.pth", "score_01_player_2_checkpoint_actor.pth"),
        2: ("score_01_player_1_checkpoint_actor.pth", "score_03_player_2_checkpoint_actor.pth"),
        3: ("score_05_player_1_checkpoint_actor.pth", "score_05_player_2_checkpoint_actor.pth"),
    }
    if level not in level_files:
        raise ValueError(f"Invalid player level {level}. Choose 1, 2, or 3.")
    f1, f2 = level_files[level]
    agent_1.actor_local.load_state_dict(torch.load(f1, map_location="cpu", weights_only=False))
    agent_2.actor_local.load_state_dict(torch.load(f2, map_location="cpu", weights_only=False))
    print(f"Loaded weights for Level {level}: {f1} & {f2}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run trained MADDPG agents in the Unity Tennis environment.")
    parser.add_argument("--level", type=int, choices=[1, 2, 3], default=None, help="Player skill level (1=poor, 2=mixed, 3=good)")
    parser.add_argument("--episodes", type=int, default=5, help="Number of episodes to play")
    parser.add_argument("--no-graphics", action="store_true", help="Run Unity in headless (-nographics -batchmode) mode")
    parser.add_argument("--train-mode", action="store_true", help="Run at training speed instead of real-time visualization speed")
    args = parser.parse_args()

    level = args.level
    if level is None:
        print("Please input the player-level (1 = poor, 2 = mixed, 3 = good):")
        level = int(input().strip())

    exe_path = find_tennis_executable()
    env = UnityEnvironment(file_name=exe_path, no_graphics=args.no_graphics)
    try:
        brain_name = env.brain_names[0]
        brain = env.brains[brain_name]
        env_info = env.reset(train_mode=args.train_mode)[brain_name]

        num_agents = len(env_info.agents)
        action_size = brain.vector_action_space_size
        state_size = env_info.vector_observations.shape[1]

        agent_1 = Agent(state_size=state_size, action_size=action_size, num_agents=num_agents, random_seed=24)
        agent_2 = Agent(state_size=state_size, action_size=action_size, num_agents=num_agents, random_seed=24)
        load_level_weights(level, agent_1, agent_2)

        episode_scores = []
        for ep in range(1, args.episodes + 1):
            env_info = env.reset(train_mode=args.train_mode)[brain_name]
            states = env_info.vector_observations
            scores = np.zeros(num_agents)
            steps = 0
            while True:
                actions = np.zeros((num_agents, action_size))
                actions[0] = agent_1.act(states[0], add_noise=False)
                actions[1] = agent_2.act(states[1], add_noise=False)
                env_info = env.step(actions)[brain_name]
                states = env_info.vector_observations
                scores += env_info.rewards
                steps += 1
                if np.any(env_info.local_done):
                    break
            ep_max = float(np.max(scores))
            episode_scores.append(ep_max)
            print(f"Episode {ep}/{args.episodes} | Steps: {steps:4d} | Max Score: {ep_max:.3f} (P1: {scores[0]:.3f}, P2: {scores[1]:.3f})")
        print(f"Average Score over {args.episodes} episodes: {np.mean(episode_scores):.3f}")
    finally:
        env.close()


if __name__ == "__main__":
    main()
