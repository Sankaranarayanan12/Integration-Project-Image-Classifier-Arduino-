import cv2 as cv
import requests 
import serial

ser = serial.Serial('COM7', 9600)

url="http://localhost:80/predict"

cap=cv.VideoCapture(0)

while True:
    ret,frame=cap.read()

    if not ret:
        break
    
    video=cv.imencode('.jpg',frame)[1]
    files={"file":("frame.jpg",video.tobytes(),"image/jpeg")}
    response=requests.post(url,files=files)
    result=response.json()
    print(result)
    if result["class"]=="human hand":
        ser.write(b'A')
    elif result["class"]=="water bottle":
        ser.write(b'B')
    elif result["class"]=="closed book":
        ser.write(b'C')
    


    
    if cv.waitKey(1) & 0xFF==ord('q'):
        break
cap.release()
cv.destroyAllWindows()



