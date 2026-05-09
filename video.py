import cv2 as cv 

# img = cv.imread('PHOTOS/cat.jpg') 

# cv.imshow('cat',img)

#Reading Videos
capture  = cv.VideoCapture('VIDEOS/tortoise.mp4')

while True:
    isTrue, frame = capture.read()

    if not isTrue:
        print("Failed to read video or end of video reached")
        break
    
    cv.imshow('VIDEOS', frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()
