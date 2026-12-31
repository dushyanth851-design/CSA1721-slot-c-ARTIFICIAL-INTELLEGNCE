 "experiment 6
>>> room = ["Dirty", "Dirty"]
...
... for i in range(2):
...     print("Cleaning room", i + 1)
...     room[i] = "Clean"
...
... print("Final Status:", room)
...
Cleaning room 1
Cleaning room 2
Final Status: ['Clean', 'Clean']
>>>
>>>
>>>experiment 7

>>> graph = {
...     'A': ['B', 'C'],
...     'B': ['D', 'E'],
...     'C': ['F'],
...     'D': [],
...     'E': [],
...     'F': []
... }
...
... visited = []
... queue = ['A']
...
... while queue:
...     node = queue.pop(0)
...
...     if node not in visited:
...         print(node, end=" ")
...         visited.append(node)
...         queue.extend(graph[node])
...
A B C D E F >>>
>>>
>>>experiment 8

>>> graph = {
...     'A': ['B', 'C'],
...     'B': ['D', 'E'],
...     'C': ['F'],
...     'D': [],
...     'E': [],
...     'F': []
... }
...
... visited = []
...
... def dfs(node):
...     if node not in visited:
...         print(node, end=" ")
...         visited.append(node)
...
...         for n in graph[node]:
...             dfs(n)
...
... dfs('A')
...
A B D E C F >>>
>>>
>>>experiment 9
>>> import itertools
...
... graph = [
...     [0, 10, 15],
...     [10, 0, 20],
...     [15, 20, 0]
... ]
...
... cities = [0, 1, 2]
... min_cost = 999
...
... for path in itertools.permutations(cities):
...     cost = 0
...
...     for i in range(len(path) - 1):
...         cost += graph[path[i]][path[i + 1]]
...
...     cost += graph[path[-1]][path[0]]
...
...     if cost < min_cost:
...         min_cost = cost
...         best_path = path
...
... print("Best Path:", best_path)
... print("Minimum Cost:", min_cost)
...
Best Path: (0, 1, 2)
Minimum Cost: 45
>>>
>>>experiment 10
>>>
>>>
>>> graph = {
...     'A': [('B', 1), ('C', 3)],
...     'B': [('D', 2)],
...     'C': [('D', 1)],
...     'D': []
... }
...
... h = {'A': 3, 'B': 2, 'C': 1, 'D': 0}
...
... open_list = [(3, 0, 'A')]
... visited = []
...
... while open_list:
...     open_list.sort()
...     f, cost, node = open_list.pop(0)
...
...     if node == 'D':
...         print("Goal reached:", node)
...         print("Cost:", cost)
...         break
...
...     if node not in visited:
...         visited.append(node)
...
...         for next_node, weight in graph[node]:
...             new_cost = cost + weight
...             new_f = new_cost + h[next_node]
...             open_list.append((new_f, new_cost, next_node))
...
Goal reached: D
Cost: 3
>>>
>>>