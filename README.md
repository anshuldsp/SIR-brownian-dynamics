# SIR Agent-Based Simulation with Brownian Dynamics

This simulation models the spread of a disease using the classic **SIR model** (Susceptible–Infected–Recovered) in a 2D agent-based setup.  
The initial version of this model was developed during the **first wave of the COVID-19 pandemic** as an exploratory and educational tool.

It is an **oversimplified model**, intended to help understand basic principles behind:
- Infection spread dynamics
- Mortality-related factors
- Quarantine effects
- Partial lockdowns

However, it does **not aim to accurately reproduce real-world epidemiological outcomes**.

## 🔬 Features
- Brownian motion for mobile agents
- Social distancing: fixed fraction of the population
- Real-time animated visualization of:
  - Agent positions (color-coded by health status)
  - Normalized SIR curve (fractions of population)

## 📈 Parameters

| Parameter           | Value |
|---------------------|--------|
| N (agents)          | 800    |
| L (box size)        | 20     |
| dt (time step)      | 0.01   |
| D (diffusion)       | 0.2    |
| Infection radius    | 0.5    |
| Infection prob.     | 1.0    |
| Recovery time       | 200    |
| Social distancing   | 0.75   |
| Steps               | 1000   |

## ▶️ Usage

Install dependencies:

```bash
pip install numpy matplotlib
```

Install ffmpeg for saving `.mp4`:

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg
```

Then run:

```bash
python sir_combined_animation.py
```

It will generate:

- `sir_combined_animation.mp4`: animated video with real-time simulation

## 📄 Output

- Real-time agent animation with live SIR curve
- Video saved as `.mp4`
- Frame preview for documentation (`example_frame.png`)

## 🖼️ Example Output

![Preview](example_frame.png)

## 🔗 Related Resources (Worth Exploring)

- 🎥 [Simulating an epidemic (3Blue1Brown)](https://www.youtube.com/watch?v=gxAaO2rsdIs)
- 🎥 [Agent-based SIR animation](https://www.youtube.com/watch?v=f1Ewm1hyPWY)
- 📰 [Washington Post: Why outbreaks like coronavirus spread exponentially](https://www.washingtonpost.com/graphics/2020/world/corona-simulator/)
- 🧠 [Melting Asphalt: Outbreak Simulation](https://meltingasphalt.com/interactive/outbreak/)

## 📄 License

MIT License
