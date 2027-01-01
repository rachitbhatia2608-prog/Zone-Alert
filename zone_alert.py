import cv2
import winsound
from ultralytics import YOLO

model = YOLO("yolo11n-pose.pt")
cap = cv2.VideoCapture(0)

# the restricted zone: left, top, right, bottom
zx1, zy1, zx2, zy2 = 350, 100, 620, 460
frames_inside = 0

while True:
	ok, frame = cap.read()
	if not ok:
		print("Webcam not working")
		break

	frame = cv2.flip(frame, 1)
	results = model(frame, conf=0.4, classes=[0], verbose=False)
	someone_inside = False

	for person in results[0].keypoints.xy:
		for px, py in person:
			px, py = int(px), int(py)
			if px == 0 and py == 0:
				continue

			cv2.circle(frame, (px, py), 5, (0, 255, 255), -1)

			if zx1 < px < zx2 and zy1 < py < zy2:
				someone_inside = True

	if someone_inside:
		frames_inside += 1
	else:
		frames_inside = 0

	colour = (255, 0, 0)
	if frames_inside >= 5:
		colour = (0, 0, 255)
		cv2.putText(frame, "ALERT! PERSON IN ZONE", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

	if frames_inside == 5:
		winsound.PlaySound("SystemHand", winsound.SND_ALIAS | winsound.SND_ASYNC)

	cv2.rectangle(frame, (zx1, zy1), (zx2, zy2), colour, 3)
	cv2.imshow("Day 6", frame)

	if cv2.waitKey(1) == ord("q"):
		break

cap.release()
cv2.destroyAllWindows()