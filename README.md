## Features
- Simulate hourly stock price path given the start price, drift, and volatility from Geometric Bromian Motion. 
- Plot the price path as a line chart

## Input parameters
| Variable | Description |
|----------|-------------|
| S0       | Starting stock price |
| mu       | Drift (expected return) |
| sigma    | Volatility of the stock |
| days     | Number of days to simulate |
| num_sim  | Number of simulation runs |


## Instalation and Running
```bash
conda env create -f montecarlo.yml
conda activate montecarlo
python app.py

