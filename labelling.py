import numpy as np
import torch

data = np.load("Spectrograms_Jap_tit/61846/segment_1.npy")
t = torch.from_numpy(data)

print(t)