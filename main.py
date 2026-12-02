import cv2 
import numpy as np
import math


caracteres = np.array(['@', '#', '%', '*', '+', '=', '-', ':', '.', ' '])

#donde vamos a poner los caracteres
def crear_lienzo(cap_var):
    frame_width = int(cap_var.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap_var.get(cv2.CAP_PROP_FRAME_HEIGHT))
    lienzo= np.zeros((frame_height,frame_width,3),dtype=np.uint8)
    return lienzo

#logica para no tener cada caracter por cada pixel
def resize_image(img_ex):
    new_width = 128
    new_height = 72
    resized_image = cv2.resize(img_ex, (new_width, new_height))

    return resized_image


def img_to_ascii(frame,caracteres):
    img=frame
    x,y,z = img.shape  
    intensidad_img = img.mean(axis=2)  # shape (H, W) promedio entre la intensidad de pixel
    img_ascii=np.empty([x, y, z+1],dtype='<U5') #img holder para poner lo caracteres
    for i in range(x):
        for j in range(y):
            rgb= intensidad_img[i,j]
            rgb_div= rgb / 256
            rgb_mul = rgb_div * 10
            rgb_mod = math.floor(rgb_mul)
            img_ascii[i, j, 0] = caracteres[rgb_mod]
            img_ascii[i, j, 1:] = img[i, j, 0:]  
            
    return img_ascii



def pintar_lienzo(lienzo, img_ascii):
    x_with=0
    y_with=0
    for y in range(np.shape(img_ascii)[0]):
        y_with=10*y
        for x in range(np.shape(img_ascii)[1]):
            x_with=10*x
            img=cv2.putText(lienzo,img_ascii[y,x,0],(x_with,y_with),cv2.FONT_HERSHEY_SIMPLEX, 0.3, (int(np.float32(img_ascii[y,x,1])), int(np.float32(img_ascii[y,x,2])), int(np.float32(img_ascii[y,x,3]))), 2)

    return img
    

##########

path = "/home/fernandoboot/Dev/regalo-fer/video/Purple Tulip Blooming 4K Timelapse.mp4"
cap = cv2.VideoCapture(path)
lienzo= crear_lienzo(cap)
if not cap.isOpened():
    print("Error: Could not open video file.")
else:
    print("Video file opened successfully!")
ret, frame = cap.read()
frame = resize_image(frame)
img= img_to_ascii(frame,caracteres)
frame= pintar_lienzo(lienzo,img)



cv2.imshow("Frame", frame)



cv2.waitKey(0)
cv2.destroyAllWindows()


"""
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
 
# Define the codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("output.avi", fourcc, 30.0, (frame_width, frame_height))
"""



"""
while True:
    ret, frame = cap.read()
    if not ret:
        print("End of video or error occurred.")
        break
        
    frame=resize_image(frame)
    frame=img_to_ascii(frame,caracteres)

    out.write(frame)
    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break



# Release everything
cap.release()
out.release()
cv2.destroyAllWindows()
"""

