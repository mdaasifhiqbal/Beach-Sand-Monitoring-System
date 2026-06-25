import cv2

print("Program Started")

img = cv2.imread("dataset/sand1.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 50, 150)

cv2.imwrite("Output/edges_sand1.jpg", edges)

print("Edge image saved successfully")
print("Program Finished")