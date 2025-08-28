from turtle import color
import numpy as np
import opusFC as opusFC
from pandas import *
import matplotlib.pyplot as plt
import pylab
  
sampleName = "cyanophenol"
backgroundFile = "background.0"
sampleFile = "sample.0"

background = opusFC.listContents(backgroundFile)
sample = opusFC.listContents(sampleFile)


background_data = opusFC.getOpusData(backgroundFile, background[0] )
x_background = (background_data.x).tolist()
y_background = (background_data.y).tolist()
  
d_background = {'Wavelength': x_background, 'Intensity': y_background}
df_background = DataFrame(data=d_background)

##### sample

sample_data = opusFC.getOpusData(sampleFile, sample[0] )

x_sample = (sample_data.x).tolist()
y_sample = (sample_data.y).tolist()
 
d_sample = {'Wavelength': x_sample, 'Intensity': y_sample}
df_sample = DataFrame(data=d_sample)


absorbance = - np.log10(df_sample['Intensity'] / df_background['Intensity'] )
absorbance = absorbance / absorbance.max()

plt.rc('font', size=8)
fig = pylab.figure(figsize=(3.25,5))
ax1 = fig.add_subplot(211)
ax2 = fig.add_subplot(212)

ax2.plot(df_sample['Wavelength'] ,absorbance , color = "k" , lw = 0.7)
ax1.plot(df_sample['Wavelength'] ,df_background["Intensity"] , color = "k" , lw = 0.7)
ax1.plot(df_sample['Wavelength'] ,df_sample["Intensity"] , color = "r" , lw = 0.7)

for ax in [ax1, ax2]:
    # ax.axvline(2180, color = "g")
    # ax.axvline(2300, color = "g")
    ax.invert_xaxis()
    # ax.set_xlim(2180,2300)

ax2.set_ylim(bottom=0)
ax2.set_xlabel('wavenumber / cm$^{-1}$')
ax1.set_ylabel('normalized absorbance')

fig.set_tight_layout(True)
ax1.title.set_text("cyanophenol")
pylab.savefig(f'absorbance{sampleName}.png', dpi=600)