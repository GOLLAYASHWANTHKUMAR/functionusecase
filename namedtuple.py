from collections import namedtuple
product = namedtuple('prd',['id','name','price'])
p1 = product(100,'desktop',56000)
print(p1)