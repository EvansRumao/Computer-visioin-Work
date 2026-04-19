import cv2 

image=cv2.imread('image3.jpeg')

blurred = cv2.GaussianBlur(image, (15,15), 0)
blur1 = cv2.medianBlur(image, 9)

cv2.imshow("original image",image)
cv2.imshow("blurred image",blurred)
cv2.imshow("blurred ",blur1)

cv2.waitKey(0)
cv2.destroyAllWindows()