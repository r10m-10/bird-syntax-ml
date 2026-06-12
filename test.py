import librosa
import numpy as np
import os
from pydub import AudioSegment
import requests
import matplotlib.pyplot as plt

params = {
    'query': 'gen:Parus sp:minor type:"call"',
    'key': '6ed1a6293f5c07fbceea1b941fee2548b44fd08c',
    'per_page': 500
}
response = requests.get('https://xeno-canto.org/api/3/recordings', params=params)
data = response.json()

def get_rec(x):
    info = data["recordings"]
    rec_index = ''
    for i in info:
        if i["id"] == x:
            rec_index = info.index(i)
    rec = info[rec_index]
    id = rec["id"]
    type = rec["type"]
    dwnld = rec["file"]
    name = rec["file-name"]
    quality = rec["q"]
    rmk = rec["rmk"]
    anot_set = rec["annotation-set"]
    
    aud = requests.get(dwnld)
    x = aud.content

    a = os.path.splitext(name)

    if a[1] == '.wav':
        fh = open("file.wav", "wb")
        fh.write(x)
        fh.close()
    else:
        fh = open("file1.mp3", "wb")
        fh.write(x)
        fh.close()
        audio = AudioSegment.from_mp3("file1.mp3")
        audio.export("file.wav", format = "wav")
        os.remove("file1.mp3")

    v = 0
    if quality< "C" and anot_set != []:
        v +=1
    elif quality < "C" and anot_set == []:
        os.makedirs(f"/home/R10M/bird-syntax-ml/Spectrograms/{id}", exist_ok=True)
        v +=2
    elif quality > "C" and anot_set == []:
        os.makedirs(f"/home/R10M/bird-syntax-ml/Spectrograms/Low_quality/{id}", exist_ok=True)
        v +=3
    else:
        os.makedirs(f"S/home/R10M/bird-syntax-ml/Spectrograms/Low_quality/{id}", exist_ok=True)
        v +=4 
    return type, dwnld, rmk, v

def mel(signal, mels, sr):
    x = librosa.feature.melspectrogram(y=signal, sr=sr, n_fft= 512, hop_length=64, n_mels=mels, fmin = 1000, fmax = 10000)
    spectrogram = librosa.power_to_db(x)
    return spectrogram

def create_spectrogram(waveform, sr, x,y):

    split = librosa.effects.split(y=waveform, top_db=15, frame_length=2048, hop_length=512)
    L = []
    for i in split:
        temp = waveform[i[0] : i[1]]
        L.append(mel(temp, 90, sr ))
    
    count = 0
    for i in L:
        count+=1
        if y==2:
            np.save(f'/home/R10M/bird-syntax-ml/Spectrograms/{x}/segment_{count}.npy', i)
        else:
            np.save(f'/home/R10M/bird-syntax-ml/Spectrograms/Low_quality/{x}/segment_{count}.npy', i)
    os.remove("file.wav")
    return count

#id = str(input("Enter required ID:  "))
id = "971944"
type, dwnld, rmk, v = get_rec(id)
waveform, sr = librosa.load('file.wav')
count = create_spectrogram(waveform, sr, id,v)

for i in range(1,count+1):
    data1 = np.load(f"Spectrograms/{id}/segment_{i}.npy")
    print(data1.shape)
    librosa.display.specshow(data1, x_axis='time', y_axis='mel')
    plt.colorbar()
    plt.show()
