# The purpose of this program is to create a series of blended images at time 𝑡1 to 𝑡8, 
# so that the image from source 0 can be seen to be morphed into source 1
import cv2
import numpy as np

# Load the two source images
I0 = cv2.imread('images/I0.jpg')
I1 = cv2.imread('images/I1.jpg')

# Ensure both images are the same size
I0 = cv2.resize(I0, (500, 500))
I1 = cv2.resize(I1, (500, 500))

# Create blended images for t = 0.1 to 0.8
for t in np.arange(0.1, 0.9, 0.1):
    blended_image = cv2.addWeighted(I0, 1 - t, I1, t, 0)
    cv2.imwrite(f'blended_{int(t*10)}.jpg', blended_image)
print("Blended images created successfully.")

