graph=[
    [0,4,1,0],
    [4,0,2,5],
    [1,2,0,8],
    [0,5,8,0]
]
n=len(graph)
distance=[999,999,999,999]
visited=[False,False,False,False]
distance[0]=0
for i in range(n):
    min_distance=999
    for j in range(n):
        if distance[j]<min_distance and not visited[j]:
            min_distance=distance[j]
            u=j
    visited[u]=True
    for v in range(n):
        if graph[u][v]>0 and not visited[v]:
            if distance[v]>distance[u]+graph[u][v]:
                distance[v]=distance[u]+graph[u][v]
print("shortest distance from source to each vertex:",distance)
