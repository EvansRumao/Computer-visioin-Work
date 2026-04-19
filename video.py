import cv2

capture = cv2.VideoCapture(1)

frame_width=int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height=int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec=cv2.VideoWriter_fourcc(*'XVID')
recorder=cv2.VideoWriter("my+video.mp4",codec,20,(frame_width,frame_height))

while True:
  success,image =capture.read()
  if not success:
    break

  recorder.write(image)
  cv2.imshow("Recording live",image)

  if cv2.waitKey(1) & 0Xff ==ord('q') :
    break

capture.release()
recorder.release()
cv2.destroyAllWindows();  