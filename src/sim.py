import numpy as np

def price_path(S0:float,sig:float,mu:float,days:int,num_sim:int):
  '''Uses Geometric Brownian Motion (GBM) to simulate price path
  Parameters:
  _________________________________________
  S0: starting price
  sig: volatility - how sharply prices change in short term
  mu: drift - general trend of prices across time
  days: number of days simulated
  num_sim: number of simulations performed
  Returns:
  _________________________________________
  price_paths: trend of price over the days for each simulation
  final_prices: list of prices at the end of simulations'''
  t = 1/24/252 #252 trading days per year, hourly path displayed
  price_paths = np.empty((num_sim,24*days),dtype=float)
  final_prices = np.empty(num_sim,dtype=float)
  for i in range(num_sim):
    result = S0
    for ii in range(days*24):
      price_paths[i,ii] = result
      result*=np.exp((mu-0.5*sig**2)*t+sig*np.random.normal(0,1)*t**0.5)
    final_prices[i] = price_paths[i,-1]
  return price_paths,final_prices

      


  
