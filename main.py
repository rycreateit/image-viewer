#Import the image I/O module
from skimage import io
import matplotlib.pyplot as plt

#Read the image
img = io.imread('images/cat.jpg')

#Display the image
io.imshow(img)
plt.axis('off')
plt.show()

#Get image resolution
print("\nImage Information:")
print("Image Shape:", img.shape)
print("Image Height:", img.shape[0], "pixels")
print("Image Width:", img.shape[1], "pixels")

#Get color channels
if img.ndim == 3:
    print("Color Channels:", img.shape[2])
else:
    print("Color Channels: 1 (Grayscale)")