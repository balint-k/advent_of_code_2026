
import os

for file in os.listdir(os.path.dirname(__file__)):
    if file.endswith(".py"):
        __import__(f"src.{file[:-3]}")
