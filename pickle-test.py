import pickle

data = [10,20,30,40];
file = open('writedata.txt','wb')
pickle.dump(data,file)