import src.sim as sim
import src.visual as visual
x,y = sim.price_path(100,0.2,0.08,36,36)
print(x)
print(y)
visual.plot_price(x,5)

