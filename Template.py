import matplotlib.pyplot as plt
import math
import random
class Template:
    def Average(lst):
        return sum((lst)) / len(lst)

    def Distance(point1X, point2X, point1Y, point2Y):
        return math.sqrt(((point2X) - (point1X))**2 + ((point2Y)- (point1Y))**2)
    def readPoints(fileName):
        listofx = []
        listofy = []
        listXaY=[]
        fr=open(fileName, 'r') 
        for line in fr:
            if(line=='X,Y\n'):
                continue
            else:
                listXaY=line.split(',')
                x=listXaY[0]
                y=listXaY[1]
                pos=y.find('\n')
                ny=y[0:pos]
                listofx.append(float(x))
                listofy.append(float(ny))
                listXaY=[]
        pointCount = len(listofx)
        return listofx, listofy, pointCount
    def initCentroids(listofx, listofy, K):
        indices = random.sample(range(len(listofx)), K)
        Centroids = [[listofx[i], listofy[i]] for i in indices]
        return Centroids
    def initClusters(K):
        clusters = []
        for i in range(K):
            clusters.append([[], []])
        return clusters
    def rebuildClusters(pointCount, Centroids, listofx, listofy, K):
        clusters = Template.initClusters(K)
        for i in range(pointCount):
            x = listofx[i]
            y = listofy[i]
            distances = [Template.Distance(x, c[0], y, c[1]) for c in Centroids]
            nearest = distances.index(min(distances))
            clusters[nearest][0].append(x)
            clusters[nearest][1].append(y)
        return clusters

    def reCalclculateCentroids(clusters, K):
        NewCentroids = []
        for i in range(K):
            if len(clusters[i][0]) > 0:
                newX = Template.Average(clusters[i][0])
                newY = Template.Average(clusters[i][1])
            else:
                newX, newY = 0,0
            NewCentroids.append([newX, newY])
        return NewCentroids

    def calculateLossValue(NewCentroids, Centroids, K):
        loss = 0
        for i in range(K):
            loss += Template.Distance(NewCentroids[i][0], Centroids[i][0], NewCentroids[i][1], Centroids[i][1])
        return loss

    def K_Means_iteration(pointCount, listofx, listofy, Centroids, K):
        clusters = Template.rebuildClusters(pointCount, Centroids, listofx, listofy, K)
        NewCentroids = Template.reCalclculateCentroids(clusters, K)
        loss = Template.calculateLossValue(NewCentroids, Centroids, K)
        return clusters, loss, NewCentroids

    def showClusters(clusters, Xlabel, Ylabel, K, Colors):
        for i in range(K):
            plt.scatter(clusters[i][0], clusters[i][1], color=Colors[i])
        plt.xlabel(Xlabel)
        plt.ylabel(Ylabel)
        plt.title("K-Means Clustering Result")
        plt.show()
