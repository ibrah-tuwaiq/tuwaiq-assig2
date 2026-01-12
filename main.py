import cv2
import numpy as np
from matplotlib import pyplot as plt

image, image2 = cv2.imread('img/test1.jpg'), cv2.imread('img/test2.jpg') 

print(f"the first image shape: {image.shape}")
print(f"the second image shape: {image2.shape}")
image2 = cv2.resize(image2, (image.shape[1], image.shape[0]))
print("\033[92mthe second image has been reshaped to match with the first image ✓ \n\033[0m")
print("the rashaped image: ", image2.shape)

addition = cv2.addWeighted(image, 0.5, image2, 0.4, 0)
sub = cv2.subtract(image, image2)

plt.imshow(cv2.cvtColor(addition, cv2.COLOR_BGR2RGB))
plt.show()

plt.imshow(cv2.cvtColor(sub, cv2.COLOR_BGR2RGB))
plt.show()
