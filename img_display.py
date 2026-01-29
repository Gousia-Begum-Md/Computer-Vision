import cv2
img = cv2.imread(r"img\Galaxy.jpg", 1)

#imread will take two parameters
#1st parametr is image path,
#2nd parameter is flag 0, 1, -1

#display the image
#2 parameters as input
#1st parameter is window name
#2nd parameter is variable
ig = cv2.imread(r"img\Nebula.jpg", -1)
print(ig)
cv2.imshow('Carina', ig)

img = cv2.resize(img, (500, 500))
ig = cv2.resize(ig, (500, 500))
print(img)
cv2.imshow('Milky Way', img)
add = img+ig
print(add)
cv2.imshow('Added', add)
cv2.waitKey(0)
#-215assertion error means image file didn't read properly
#unicode error 
cv2.destroyAllWindows()
#used to kill the windows
#if you name anything in it it'll kill that particular time 

