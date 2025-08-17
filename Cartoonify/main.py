import cv2
import os
import argparse

img_path = os.path.join('.', 'Cartoonify', 'girl.jpg')

def cartoonify(img):
        
        color = cv2.bilateralFilter(img, 9, 75, 75)

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gray_blur = cv2.medianBlur(gray, 7)
        edges = cv2.adaptiveThreshold(gray_blur, 255,
                                      cv2.ADAPTIVE_THRESH_MEAN_C,
                                      cv2.THRESH_BINARY,
                                      blockSize=9, C=2)

        cartoon = cv2.bitwise_and(color, color, mask=edges)

        return img, cartoon
        

args = argparse.ArgumentParser()

args.add_argument("--mode", default='webcam')
args.add_argument("--filePath", default=img_path)

args = args.parse_args()

if args.mode in ['image']:
    img = cv2.imread(args.filePath)

    img, cartoon = cartoonify(img)

    cv2.imshow("Original", img)
    cv2.imshow("Cartoon", cartoon)
    cv2.waitKey(0)


elif args.mode in ['webcam']:
    webcam = cv2.VideoCapture(0)

    while True:
        ret, frame = webcam.read()

        frame, cartoon = cartoonify(frame)
        cv2.imshow("Original", frame)
        cv2.imshow("Cartoon", cartoon)

        if not ret:
            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break


    webcam.release()
    cv2.destroyAllWindows()

