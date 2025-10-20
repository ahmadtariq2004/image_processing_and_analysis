# Task 1 - Using imread() and imshow() from OpenCV and Matplotlib

import cv2                # for imread() and imshow()
import matplotlib.pyplot as plt  # for displaying image using Matplotlib

img = cv2.imread('Image.jpg') 

if img is None:
    print("Error: Image not found or failed to load.")
else:
    
    cv2.imshow('OpenCV Image (imshow)', img)

   
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title('Image using Matplotlib')
    plt.axis('off')
    plt.show()

  
    cv2.waitKey(0)
    cv2.destroyAllWindows()
