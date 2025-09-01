import gymnasium as gym
import numpy as np

class UAV_Env(gym.Env):
    
    def __init__(self):
        super(UAV_Env, self).__init__()

        # Number of Birds
        self.num_birds = 200
        
        # Define action space and observation space
        self.action_space = gym.spaces.Discrete(5)            # ('F', 'L', 'R', 'U', 'D')

        low = np.array([[0, -10, -5]]*(self.num_birds + 1))     # (Birds + UAV)
        high = np.array([[20, 10, 5]]*(self.num_birds + 1))

        self.observation_space = gym.spaces.Box(low=low, high=high, shape=(self.num_birds + 1, 3), dtype=np.float32)  

        # Initialising vairbales for current and next state
        self.state = None

        self.uav_start = np.array([0, 0, 0], dtype=np.float32)

        self.uav_goal = np.array([19, 0, 0], dtype= np.float32)             

        self.birds_vel = None
        

    def reset(self, seed:int=None):

        if seed is not None:
            np.random.manual_seed(seed)

        # Reset the environment to its initial state
        states = []
        birds_vel = []
        states.append(self.uav_start)      

        for bird in range(self.num_birds):
            x = np.random.uniform(10, 19)
            y = np.random.uniform(-8, 8)
            z = np.random.uniform(-2, 2)

            u = np.random.uniform(-0.7,-0.5)
            v = np.random.uniform(-0.5,0.5)
            w = np.random.uniform(-0.2,0.2)

            states.append(np.array([x, y, z]))
            birds_vel.append(np.array([u, v, w]))

        self.state = states
        self.birds_vel = birds_vel

        return np.array(self.state), {}

    
    def update_birds(self):
        birds_state = self.state[1:]
        new_birds_state = []
        for i in range(self.num_birds):
            new_birds_state.append(birds_state[i] + self.birds_vel[i] + np.random.uniform(-0.2, 0.2, 3))
        return new_birds_state


    def step(self, action):
        done = False
        uav_state = self.state[0].copy()
        birds_state = self.update_birds()
        next_state = []

        if action == 0:      # 'F'
            uav_state[0] += 1
            ra = -1
            
            
        elif action == 1:    # 'L'
            uav_state[0] += 0.7
            uav_state[1] += 0.3
            ra = -3
        
        elif action == 2:    # 'R'
            uav_state[0] += 0.7
            uav_state[1] -= 0.3
            ra = -3
        
        elif action == 3:    # 'U'
            uav_state[0] += 0.8
            uav_state[2] += 0.2
            ra = -5
       
        elif action == 4:    # 'D'
            uav_state[0] += 0.8
            uav_state[2] -= 0.2
            ra = -2

        next_state.append(uav_state)

        for bird in birds_state:
            next_state.append(bird)

        ###   REWARD   ###
       
        if np.linalg.norm(uav_state-self.uav_goal) <= 1:
            done = True
            reward = 100 + ra

        elif uav_state[0] >= self.uav_goal[0]:
            done = True
            reward = 0 + ra

        elif any(collision(uav_state, birds_state) for bird_state in birds_state):
            reward = -50 + ra

        else:
            reward = -1 + ra

        self.state = next_state

        return next_state, reward, False, done, {}

        # return next_state, reward, done, {}


    def render(self, mode='human'):
        # Render the environment
        print(f"Current UAV State: {self.state[0]}")

    def close(self):
        pass


def collision(uav, bird):
        if np.linalg.norm(uav - bird) < 5:
            return True
        else:
            return False