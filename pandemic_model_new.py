import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random

# Parameters
N = 800
L = 20
dt = 0.01
infection_radius = 0.5
infection_prob = 1.0
recovery_time = 200
social_distancing_fraction = 0.75
steps = 1200
D = 0.5  # diffusion coefficient

# Initialize agent states
states = np.zeros(N, dtype=int)  # 0=SUS, 1=INF, 2=REC
states[0] = 1
recovery_timers = np.zeros(N, dtype=int)
positions = np.random.rand(N, 2) * L
moving_agents = np.random.rand(N) > social_distancing_fraction

# History for plotting
sir_array = []
t_vals = [0.0]
sir_vals = [[N - 1, 1, 0]]

# Plot setup
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Agent scatter plot
scat = ax1.scatter(positions[:, 0], positions[:, 1], c='blue', s=10)
ax1.set_xlim(0, L)
ax1.set_ylim(0, L)
ax1.set_aspect('equal')
title1 = ax1.set_title("")

# SIR line plot
line_s, = ax2.plot(t_vals, [sir_vals[0][0]], label="Susceptible", color="blue")
line_i, = ax2.plot(t_vals, [sir_vals[0][1]], label="Infected", color="red")
line_r, = ax2.plot(t_vals, [sir_vals[0][2]], label="Recovered", color="green")
ax2.set_xlim(0, dt * steps)
ax2.set_ylim(0, N)
ax2.set_xlabel("Time")
ax2.set_ylabel("Population %")
ax2.set_title("SIR Dynamics")
ax2.legend()
ax2.grid(True)

# Update function
def update(frame):
    global positions, states, recovery_timers

    # Brownian motion for mobile agents
    noise = np.random.normal(0, np.sqrt(2 * D * dt), size=(N, 2))
    positions[moving_agents] += noise[moving_agents]
    positions %= L

    # Infection + recovery
    for i in range(N):
        if states[i] == 1:
            for j in range(N):
                if states[j] == 0:
                    dist = np.linalg.norm(positions[i] - positions[j])
                    if dist < infection_radius and random.random() < infection_prob:
                        states[j] = 3  # exposed
            recovery_timers[i] += 1
            if recovery_timers[i] > recovery_time:
                states[i] = 2

    states[states == 3] = 1  # finalize infections

    # Update colors
    colors = ['blue' if s == 0 else 'red' if s == 1 else 'green' for s in states]
    scat.set_offsets(positions)
    scat.set_color(colors)

    # Update SIR tracking
    s = np.sum(states == 0)
    i = np.sum(states == 1)
    r = np.sum(states == 2)
    sir_array.append([s, i, r])
    t_vals.append(frame * dt)
    sir_vals.append([s, i, r])

    # Update title and SIR plot
    title1.set_text(f"Step {frame}, S={s}, I={i}, R={r}")
    line_s.set_data(t_vals, [x[0] / N for x in sir_vals])
    line_i.set_data(t_vals, [x[1] / N for x in sir_vals])
    line_r.set_data(t_vals, [x[2] / N for x in sir_vals])
    ax2.set_xlim(0, max(5 * dt, t_vals[-1]))
    ax2.set_ylim(0, 1.0)


# Create animation
ani = FuncAnimation(fig, update, frames=steps, interval=5, repeat=False)

# Save to .mp4
ani.save("sir_combined_animation.mp4", writer='ffmpeg', fps=30)

# Show (optional)
plt.tight_layout()
plt.show()
