#import sys

#sys.path.append(".")
from . import base

class comboBox(base.base):
	def __init__(self, master):
		super().__init__(master)
		self.values = []
		self.var = StringVar()
		self.box = ttk.Combobox(self, textvariable = self.var)
		self.box.grid(sticky="ew")
		self.box["values"] =[]
	
	def get(self):
		print("Return")
		return self.var.get()
		
	def add(self, value):
		#print((self.box["values"]))
		self.values.append((value))
		self.box["values"] = self.values
		pass