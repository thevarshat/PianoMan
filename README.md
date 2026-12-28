# PianoMan

Architecture so far
pitch, time and duration of each note in melody is taken as input. 
pitch is sorted into a pitch class for the first model so only the note remains which can be converted to chroma.
We make a 28 dimensional vector [first 12 elements represent chroma encoding of melody, next 4 represent the beat of the bar, 12 is the dimension of the embedding]
(chroma is the duration of each of the notes occurring in the beat divided by the length of the beat, giving a fractional intensity of each note)
(for training it is further transposed to a random key)
The embedding is pretrained through an MLP of 3 layers where 
