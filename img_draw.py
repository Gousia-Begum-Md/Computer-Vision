import cv2
import numpy as np
img = cv2.imread(r"img\Nebula.jpg",1)

cv2.line(img, (50,70), (200,350), (255,0,0), 3)
#6 parameters
#image, startpoint, endpoint, colour, thickness or line_type
cv2.rectangle(img, (50,70), (200,350), (0,0,255), 3)
cv2.rectangle(img, (100,200), (200,100), (0,0,255), 3)
cv2.circle(img,(50,70),50,(0,255,0),3)
#circle follows order in parameters
#(img, center, radius, color, thickness)
cv2.putText(img, "Hello Earth!", (255,300), 1, 3, (245,245,245), 2)
#img, text, location, font number, font size, color, thickness


cv2.imshow('new ', img)
cv2.imwrite('img/new_nebula.jpg', img)
#imwrite is to save
cv2.waitKey(0)
cv2.destroyAllWindows()
