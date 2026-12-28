TO-DO:
cut 17dim to 16dim
add harmonic indication in chroma
put in entire subsongs in training at once
try 256 for hidden layer
weigh chd notes better
reduce embedding to 4 dimensions

CODING STUFF:
flatnonzero returns a 1D array of indices for the nonzero elements of flattened version of input. (eg 2*3 matrix->1*6 matrix)

for p in Path("/kaggle/input").rglob("beat_midi.txt")):
recursive glob searches in every subfolder to find each beat_.., 

np.eye(..  ) creates unit diagonal matrix

ARCHITECTURAL STUFF:
used a 4 ele array to represent beat number instead of a single int so that four diff directions can learn about likelihood of chord change on that beat. if different beats are represented as different ints, they all contribute to the same direction but say a 4th beat would contribute unfairly more than the 2nd beat. 

https://www.geeksforgeeks.org/deep-learning/binary-cross-entropy-log-loss-for-binary-classification/
