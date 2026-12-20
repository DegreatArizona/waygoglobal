import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from waygo.wsgi import application
app = application
