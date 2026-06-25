import cv2

print("Program Started")

img = cv2.imread("dataset/sand1.jpg")

if img is None:
    print("Image not found!")
else:
    print("Image loaded successfully")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    print("Converted to grayscale")

    cv2.imwrite("output/gray_sand1.jpg", gray)

    print("Image saved")

    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Program Finished")