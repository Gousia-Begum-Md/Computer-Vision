import cv2

cam = cv2.VideoCapture(0)
#to accress camera

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(r"C:\Users\mda13\OneDrive\Desktop\Computer_Vision\img\video.mp4", fourcc, 20.0, (640, 480))
#location, variable, fps, pixel quality(width,height)

while True:
    ret, frame = cam.read()
    if not ret:
        break
    
    #to store and return the data which is readed from cam in a loop
    cv2.putText(frame, "Hello Gousia!", (10,40), 5, 1, (45,255,0))
                                        #left,top
    cv2.rectangle(frame, (190,350), (410,50), (180,180,180), 3)
    #distances from (top right corner(left, top), top left corner(left, top))
    cv2.rectangle(frame, (250,300), (350,250), (0,255,255), 3)
    cv2.circle(frame,(250,170),50,(255,255,255),3)
    cv2.circle(frame,(350,170),50,(255,255,255),3)
    
    cv2.imshow("Gousia's Camera", frame)
    out.write(frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        #to quit from while and to press q to quit
        break
cam.release()
out.release()
#to close camera
cv2.destroyAllWindows()
