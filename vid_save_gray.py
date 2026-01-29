import cv2
vid = cv2.VideoCapture(r"img\Predestination.mp4")

if not vid.isOpened():
    print("Input video not opened")
    exit()
    
width  = int(vid.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(vid.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(r"img\gray_climax.mp4", fourcc, 25, (width, height))

if not out.isOpened():
    print("Output writer not opened")
    exit()
while True:
    ret, frame = vid.read()
    if not ret:
        break
    cv2.putText(frame, "Guess the number of persons!", (10,40), 5, 1, (45,255,0))
                                        #left,top
    cv2.rectangle(frame, (190,350), (410,50), (180,180,180), 3)
    #distances from (top right corner(left, top), top left corner(left, top))
    cv2.rectangle(frame, (250,300), (350,250), (0,255,255), 3)
    cv2.circle(frame,(250,170),50,(255,255,255),3)
    cv2.circle(frame,(350,170),50,(255,255,255),3)
    out.write(cv2.cvtColor(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR))

    cv2.imshow("Gray Video", cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

vid.release()
out.release()

cv2.destroyAllWindows()
