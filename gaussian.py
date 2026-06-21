# Import the OpenCV library for image processing
import cv2

# Read the image file named 'image3.jpeg' and store it in the variable 'image'
image = cv2.imread('image3.jpeg')

# Apply Gaussian Blur to the image
# (15,15) is the kernel size and 0 lets OpenCV automatically calculate sigma
blurred = cv2.GaussianBlur(image, (15, 15), 0)

# Apply Median Blur to the image
# 9 is the kernel size used for filtering noise while preserving edges
blur1 = cv2.medianBlur(image, 9)

# Display the original image in a window titled "original image"
cv2.imshow("original image", image)

# Display the Gaussian blurred image in a window titled "blurred image"
cv2.imshow("blurred image", blurred)

# Display the Median blurred image in a window titled "blurred"
cv2.imshow("blurred", blur1)

# Wait indefinitely until a key is pressed
cv2.waitKey(0)

# Close all OpenCV windows that were opened
cv2.destroyAllWindows()
