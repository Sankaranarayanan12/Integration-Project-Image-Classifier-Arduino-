# Integration Project (Image Classifier model + Arduino Uno hardware)

### Thought Process , Workflow and tools used:
This project is a basic version of perception to action where I integrated my previously trained image classifier model based on resnet18 trained to clasify three different objects namely water bottle, human hand and closed book (https://github.com/Sankaranarayanan12/robotics-perception-pipeline.git) with arduino uno hardware components to create a basic version of perception to action where different signals were shown for each object.

These are the following tools and technologies I explored and learnt while doing this project:
1) Docker 
2) FastAPI
3) OpenCV
4) Serial Communication

So first I started this project by loading the pickle file of my already trained image classifier model. Next step was to wrap this in a fastAPI post endpoint so that the model could get image files uploaded from the client side and it returns the predicted class (the category) along with the confidence score. After this I created a dockerfile for building the image for this fastAPI script and then ran the container eventually creating a port for communication.

Next coming to the client side, here first I started off by writing the openCV commands to read video from webcam and converted each of those frames to jpeg files using the cv.imencode() and sending those files as bytes to the server using the requests package.

Now once the sever gets the image files it returns the class and the confidence score which the client stores in a variable called result. Now according to the class returned we send a letter A, B , C to the arudino program using Serial communication enabled by the serial package.

Finally coming to the arduino part I set up 2 LEDS with resistors and a buzzer and connect them to their respective pins and accordingly set the pinModes in setup(). I used one lesson I learnt from previous project that millis() is preferred over delay() because we can eliminate the unneccessary waiting time. So in the loop() we first check if 1 second has passed and then according to the letter received we send different signals  :
1) Human hand- Only one LED will glow.
2) Water bottle - Only buzzer
3) Closed book - Two LEDS will glow together.


### Follow the steps below to run the project:
1) Use the dockerfile to build the image and run the container on port 80.
2) Install opencv-contrib-python , serial and requests package for client part.
3) This project uses port COM7 change the port accrodingly .
4) Upload the arduino code using the arudion IDE to the arduino uno using a USB A-B cable.
