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