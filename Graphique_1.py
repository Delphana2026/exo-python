import matplotlib.pyplot as plt
jours = ["lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"]
température = [20,22,25,23,21,27,24]
plt.figure(figsize = (10,6))
plt.plot(jours,température,marker = "o",linewidth = 2,markersize = 8) 
plt.title("évolution des températures de la semaine")
plt.xlabel("jours") 
plt.ylabel("température(C)")
plt.grid(True,alpha = 0.3)
plt.show()


