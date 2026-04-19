import cv2



# image1=cv2.imread('Computer vision learning/alex-mares-HNIykmIJDzg-unsplash.jpg')

# image2=cv2.cvtColor(image1,cv2.COLOR_BGR2GRAY)

# if image2 is not None:
#     cv2.imshow('grayScale_image',image2)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
# else:    
#    print("Failed to load the image.")


# cv2.imwrite("grayed image.jpg",image2)   


# location=input("Enter the location of the image :")
# image1=cv2.imread(location)
# print(location)
# choice=input("1 for show the image and 2 for save the image:")

# if image1 is not None :
#   if choice == "1":
#     cv2.imshow('the image is',image1)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
#   elif choice =="2":
#     cv2.imwrite('image2.jpg',image1)
# else:
#   print("the image is not loaded properly")   


image1=cv2.imread('image1.jpg')
# image2=cv2.resize(image1,(300,300))
# resized_image=cv2.imwrite("resized_img.jpg",image2)
cropped_img=image1[100:200,50:150] #first is y axis and the next is x axis
cv2.imwrite("cropped_img.jpg",cropped_img)
cv2.imshow('the image is',cropped_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
