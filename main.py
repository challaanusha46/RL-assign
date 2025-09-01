from uav_gym import UAV_Env
from stable_baselines3 import PPO
import numpy as np

env = UAV_Env()
observation = env.reset()

model = PPO("MlpPolicy", env, verbose=1, learning_rate=0.05)
model.learn(total_timesteps=100000)

# Save the learned model weights
model.save("DQN_model")

# model = PPO.load("PPO_200_model", env)

print()
print("="*50)
print(" "*15, "LEARNING   END")
print("="*50)
print()


# Take average of Rewards of 10 Episodes
total_episodes = 200

R = {}  # Reward
H = {}  # History

for i in range(total_episodes):
    done = False
    observation, _ = env.reset()

    count = 1

    R[i+1] = 0

    while not done:
        action = env.action_space.sample()  
        current_state = env.state[0].copy()
        observation, reward, truncated, done, info = env.step(action)
        print(count,") Current UAV State  =>  ", np.round(current_state, 2), "  |   Action   =>  ", action, "  |   Reward   =>  ", reward, "  |   Next UAV State   =>  ", np.round(observation[0], 2))
        R[i+1] += reward
        count += 1

    env.reset()

    print()
    print("="*50)
    print(" "*15, "EPISODE ", i+1, " END")
    print("="*50)
    print()

print("Reward for", total_episodes, "  =>  ", R)

cum_rev = 0
for (k, v) in R.items():
    cum_rev += v

print("Cumulative  Reward:  ", cum_rev/total_episodes)