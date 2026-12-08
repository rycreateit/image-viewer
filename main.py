#Import the image I/O module
from skimage import io
import matplotlib.pyplot as plt

#Read the image
img = io.imread('images/cat.jpg')

#Display the image
io.imshow(img)
plt.axis('off')
plt.show()
