import cv2
import numpy as np
img = cv2.imread(r"img\Nebula.jpg",0)
cv2.imshow('new image', img)
cv2.imwrite('img/new_nebula.jpg', img)
#imwrite is to save
cv2.waitKey(0)
cv2.destroyAllWindows()
