import cv2

# connects to built in webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    # convers each frame into grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Webcam Feed', gray)
    # gives 1ms delay giving video effect + q key to quit
    if cv2.waitKey(1) == ord('q'):
        break
    
# ensures that python is done, now other apps can access webcam
cap.release()
cv2.destroyAllWindows()