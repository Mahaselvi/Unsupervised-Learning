#import the dependencies
import matplotlib.pyplot as plt

# check for noises and return the no.of unique clusters formed
# ignoring the outliers
def n_clusters(labels):
    "number of clusters, not counting the noise label (-1)"
    return len(set(labels))-(1 if -1 in labels else 0) #-1 refers to outliers

def plot_clusters(ax,x,labels,title):
    # mask used to separate the noise points from clustered points
    # core points are plotted first excluding the outliers
    # then teh outliers were plotted with distinct symbols
    mask=labels==-1
    ax.scatter(x[~mask,0],x[~mask,1],c=labels[~mask],s=12)
    ax.scatter(x[mask,0],x[mask,1],c='black',marker='x',s=15)
    ax.set_title(title)