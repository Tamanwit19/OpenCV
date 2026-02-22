import cv2

img = cv2.imread('./basics/pic.jpg')

finalImage = cv2.resize(img, (1000, 800))

# adding an rectangle
# (image, (top, left), (bottom, right), (color code BGR), thickness)
cv2.rectangle(finalImage, (50, 50), (200, 200), (0, 255, 0), 10)


# adding some text
# (image, text, (coords), font, fontscale, (BGR color code), thickness)
cv2.putText(finalImage, "Hello World", (10, 30), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)


cv2.imshow("display window", finalImage)
cv2.waitKey(0)
cv2.destroyAllWindows()