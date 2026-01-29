import cv2

cam = cv2.VideoCapture(0)
#to accress camera

while True:
    ret, frame = cam.read()
    #to store and return the data which is readed from cam in a loop
    cv2.putText(frame, "Hello Gousia!", (50,50), 3, 1, (255,255,0), 2)
    cv2.rectangle(frame, (50,70), (200,350), (0,0,255), 3)
    cv2.rectangle(frame, (100,200), (200,100), (0,0,255), 3)
    cv2.circle(frame,(50,70),50,(0,255,0),3)
    cv2.imshow("Gousia's Camera", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        #to quit from while and to press q to quit
        break
cam.release()
#to close camera
cv2.destroyAllWindows()
