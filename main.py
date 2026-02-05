import matplotlib.pyplot as plt
import math
import random
from Template import  Template
listofx, listofy, pointCount = Template.readPoints(r"C:\Users\2024\Desktop\k_means\data.csv")
Xlabel = "X"
Ylabel = "Y"

plt.scatter(listofx, listofy)
plt.xlabel(Xlabel)
plt.ylabel(Ylabel)
plt.title("Original Data Points")
plt.scatter(listofx, listofy)
plt.show()


totalIterations = 50
iterations = totalIterations
K = 6
Minimumloss = 0.0001

Centroids = Template.initCentroids(listofx, listofy, K)
while iterations >= 0:
    clusters, loss, Centroids =Template.K_Means_iteration(pointCount, listofx, listofy, Centroids, K)
    print("Epoch = %d" % (totalIterations - iterations + 1))
    print("Loss Function = %0.4f" % (loss))
    if (loss < Minimumloss):
        break
    iterations -= 1

Colors = ["red", "blue", "green", "black", "yellow", "purple", "magenta"]
Template.showClusters(clusters, Xlabel, Ylabel, K, Colors)
