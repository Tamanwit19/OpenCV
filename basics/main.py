import cv2

# reading picture
# 0 will load as grayscale, 1 for color, nothing written original
img = cv2.imread('./basics/pic.jpg', 1)

if img is None:
    print('Error! No pic found, Check directory')
    
# opens up pop up for image viewing
cv2.imshow('Window', img)

# waits until any key is pressed 
cv2.waitKey(0)
cv2.destroyAllWindows()