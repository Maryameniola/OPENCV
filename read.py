import cv2

image = cv2.imread('/Users/maryam/Documents/OPEN CV/PHOTOS/CAT.jpg')

if image is None:
    raise ValueError("Image not loaded")

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray_image, 50, 150)

cv2.imshow('Edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()