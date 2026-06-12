import numpy as np
import matplotlib.pyplot as plt
import librosa

data1 = np.load("Spectrograms/992368/segment_1.npy")
print(data1.shape)
librosa.display.specshow(data1, x_axis='time', y_axis='mel')
plt.colorbar()
plt.show()