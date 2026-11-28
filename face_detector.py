import cv2

a = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

video = cv2.VideoCapture(0)

while True:
    ret, frame = video.read()
    e = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    f = a.detectMultiScale(e, 1.3, 6)

    for(x,y,w,h) in f:
        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,0,255), 5)

    cv2.imshow('img', frame)
    
    if cv2.waitKey(40) & 0xff == ord('q'):
        break

video.release()
cv2.destroyAllWindows()