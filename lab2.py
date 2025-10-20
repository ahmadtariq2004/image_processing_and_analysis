import cv2
import matplotlib.pyplot as plt

img = cv2.imread('Image.jpg')

rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
gry_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow('Base Image', img)
cv2.waitKey(0)# base image histogram
plt.title('base image')
plt.xlabel('intensity')
plt.ylabel('no of pixels')
colors = ('b', 'g', 'r')
for i, col in enumerate(colors):
    hist = cv2.calcHist([img], [i], None, [256], [0, 256])
    plt.plot(hist, color=col)
plt.show()

cv2.imshow('RGB Image', rgb_img)
cv2.waitKey(0)
# RGB image histogram
plt.title('RGB image')
plt.xlabel('intensity')
plt.ylabel('no of pixels')
colors = ('r', 'g', 'b')
for i, col in enumerate(colors):
    hist = cv2.calcHist([img], [i], None, [256], [0, 256])
    plt.plot(hist, color=col)
plt.show()

cv2.imshow('HSV Image', hsv_img)
cv2.waitKey(0)
# hsv image histogram
plt.title('hsv image')
plt.xlabel('intensity')
plt.ylabel('no of pixels')
channels = ('Hue', 'Saturation', 'Value')
colors = ('r', 'g', 'b')
for i, (col, chan) in enumerate(zip(colors, channels)):
    hist = cv2.calcHist([hsv_img], [i], None, [256], [0, 256])
    plt.plot(hist, color=col, label=chan)
plt.show()

cv2.imshow('GREAY Image', gry_img)
cv2.waitKey(0)
# grey image histogram
plt.title('gray image')
plt.xlabel('intensity')
plt.ylabel('no of pixels')
hist = cv2.calcHist([gry_img], [0], None, [256], [0, 256])
plt.plot(hist, color='k')
plt.show()