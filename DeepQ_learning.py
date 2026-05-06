import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
import matplotlib.pyplot as plt

learning_rate = 0.01
memory_size = 500
target_replace = 100
    
    
class Net(nn.Module):
    def __init__(self, n_states, n_actions):
        super(Net, self).__init__()
        self.fc1 = nn.Linear(n_states, 32)
        self.fc2 = nn.Linear(32, n_actions)
        self.fc1.weight.data.normal_(0, 0.3)
        self.fc2.weight.data.normal_(0, 0.3)
        

    def forward(self, x):
        x = self.fc1(x)
        x = F.relu(x)
        out = self.fc2(x)
        return out


class DQN:

    def __init__(self, n_states, n_actions):
        # DQN is composed of target net and eval net
        self.eval_net, self.target_net = Net(n_states, n_actions), Net(n_states, n_actions) 
        self.loss = nn.MSELoss()
        self.optimizer = torch.optim.Adam(self.eval_net.parameters(), lr=learning_rate)
        self.n_actions = n_actions
        self.n_states = n_states
        self.learn_step_counter = 0  
        self.memory_counter = 0  
        self.memory = np.zeros((memory_size, 2 * self.n_states + 2))  # (memory_size , old_state + new_state + action + reward) 
    
    def choose_action(self, x, epsilon):
        for i in range(len(x)):  # normalize
            x[i] = x[i]/100 
        x = torch.unsqueeze(torch.FloatTensor(x), 0)  # (1,2)
        if np.random.uniform() < epsilon:
            action_value = self.eval_net.forward(x)
            action = torch.max(action_value, 1)[1].data.numpy()[0]
        else:
            action = np.random.randint(0, self.n_actions)
        return action

    def store_transition(self, state, action, reward, next_state):
        for i in range(len(state)):  # normalize
            state[i] = state[i]/100 
        for i in range(len(next_state)):
            next_state[i] = next_state[i]/100 
        transition = np.hstack((state, [action, reward], next_state))
        index = self.memory_counter % memory_size  # Overwrite the old sample when the replay memory is full.
        self.memory[index, :] = transition
        self.memory_counter += 1

    def learn(self):
        # target net 
        if self.learn_step_counter % target_replace == 0:
            self.target_net.load_state_dict((self.eval_net.state_dict()))
        self.learn_step_counter += 1

        # Randomly choose 16 samples from the replay memory for training
        sample_index = np.random.choice(memory_size, 16)  
        memory = self.memory[sample_index, :]  # Traning sample
        state = torch.FloatTensor(memory[:, :2])       
        action = torch.LongTensor(memory[:, 2:3])       
        reward = torch.LongTensor(memory[:, 3:4])       
        next_state = torch.FloatTensor(memory[:, 4:6])  


        q_eval = self.eval_net(state).gather(1, action) 
        q_next = self.target_net(next_state).detach()       # Prediction based on current parameter 
        q_target = reward + 0.9 * q_next.max(1)[0].unsqueeze(1)   #Target
        loss = self.loss(q_eval, q_target)
        
        # Backpropagation
        self.optimizer.zero_grad()  
        loss.backward()  
        self.optimizer.step()  

