import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def plot_price(price_path,num,display=True):
  '''Plot price path produced by Brownian method'''
  x_grid = np.array([k/24 for k in range(len(price_path[0]))])
  for i in range(num):
    plt.plot(x_grid,price_path[i],linewidth=0.5)
    plt.xlabel("Time (days)")
    plt.ylabel("Stock Price")
    plt.title("Price Path Simulation")
    plt.grid(True,'major','both')
  if display==True:
    plt.show()
  else:
    plt.savefig("static/simulation.png")
    plt.close()

def plot_price_dist(dist,display=True):
  '''Plot distribution of final prices'''
  plt.figure(figsize=(8, 6))
  plt.hist(dist)
  plt.title("Simulated Stock Price Distribution")
  plt.xlabel("Final stock prices")
  plt.ylabel("count")
  if display==True:
    plt.show()
  else:
    plt.savefig("static/simulation2.png")
    plt.close()
  