#haarcascade.xml is a machine learning based object by opencv
#it works by using harr - like features
#(edges, lines, )
#trained with +ve(how a face looks) and -ve(how a face doesn't look) images
#uses cascade classifier for rejections
#works on CPU

import cv2
face_cascade = cv2.CascadeClassifier("data\haarcascade_frontalface_default.xml")
img = cv2.imread(r'img\nd_station.jpeg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
face = face_cascade.detectMultiScale(gray,
                                     scaleFactor=1.1,
                                     minNeighbors = 5,
                                     minSize = (30,30))
#scalefactor helps in reducing the % of image's different areas
#simply it cut downs the percentage of unnecessary parts
#minNeighbours help in confirming the difference in the colors with nighbouring pixels
#it works with a voting systems
#high value means high positive
#minSize determines the range of the searching

for (x,y,w,h) in face:
    cv2. rectangle(img, (x, y), (x+w, y+h), (255,255,255), 2)

cv2.imshow("faces", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
