# read test.txt file
with open("eval.txt") as f:
    container_list = f.read().splitlines()
container_dict = {}
for id in container_list:
    if id in container_dict.keys():
        container_dict[id] = container_dict[id] + 1
    else:
        container_dict[id] = 1
        
# find id with three highest values
sorted_scores = {k: container_dict[k] for k in sorted(container_dict, key=container_dict.get, reverse=True)}
top_three = list(sorted_scores.keys())[:3]
print(top_three)
value = 1
for i in top_three:
    value = int(i) * value
print(value)