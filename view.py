import numpy as np
import matplotlib.pyplot as plt
import librosa

'''for i in range(1,3):
    data = np.load(f'Jap_tit_Spectrograms\\183004\\segment_1.npy')
    print(data.shape)
    librosa.display.specshow(data, x_axis='time', y_axis='mel')
    plt.colorbar()
    plt.show()'''

data = np.load("Spectrograms_new/986190/segment_1.npy")
print(data.shape)
librosa.display.specshow(data, x_axis='time', y_axis='mel')
plt.colorbar()
plt.show()