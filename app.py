import src.sim as sim
import src.visual as visual
from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/',methods=['POST','GET'])
def index():
  if request.method=='POST':
    sp = float(request.form['sp']) #start_price
    vol = float(request.form['vol']) #volatility
    drift = float(request.form['drift']) #drift
    days = int(request.form['days']) #number of days
    simulation = int(request.form['sim']) #number of simulations
    x,y = sim.price_path(sp,vol,drift,days,simulation)
    action = request.form.get("action")
    if action=="prices":
      print("yes")
      visual.plot_price_dist(y,display=False)
      return render_template("price_dist.html",plot_url="static/simulation2.png")
    if action=="path":
      visual.plot_price(x,simulation,display=False)
      return render_template("submit_price.html",plot_url="static/simulation.png")
  else:
    return render_template("index.html")



if __name__=="__main__":
  app.run(debug=True)