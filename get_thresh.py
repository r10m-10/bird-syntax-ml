import numpy as np
import os

thresh = []
li = os.listdir("Spectrograms/992368")
for i in li: 
    data = np.load(f"Spectrograms/992368/{i}")
    t_avg = np.mean(data, axis = 1)
    thresh.append(float(np.var(t_avg)))

thresh = np.array(thresh)
avg_thresh = np.mean(thresh)

print(avg_thresh)
