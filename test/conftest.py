import os
import sys

print("akath etti")

project_root = os.path.join(os.path.dirname(__file__) , '..')
print(project_root)

sys.path.insert(0 , project_root)
print(sys.path)