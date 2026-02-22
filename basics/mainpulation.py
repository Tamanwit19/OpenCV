import cv2

img = cv2.imread('./basics/pic.jpg')

# pcitures loaded into opencv are kept as numpy array
resized = cv2.resize(img, (500, 500))

# cropping image
# img[y_start:y_end, x_start:x_end]
cropped = img[500:800, 600:700]

# converting to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# blurring an image
blurred = cv2.GaussianBlur(img, (7,7), 0)

cv2.imshow("picture", blurred)

cv2.waitKey(0)
cv2.destroyAllWindows()