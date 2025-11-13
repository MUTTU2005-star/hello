import cv2
cat_image = cv2.imread('cat.jpg')
cv2.imshow('Cat',cat_image)
cv2.waitKey(0)
cv2.destoryAllWindows()


min_val,max_val,min_loc,max_loc = cv2.minMaxLoc(cat_image)
print(f"Minimum pixel value:{min_val},Maximum pixel value:{max_val}")

height,width,channels = cat_image.shape
print(f"image Size:{height}x{width},channels:{channels}")

x,y,size = 100,50,100
face_region = cat_image[y:y+size,x:x+size]
cv2.imshow('CatFace',face_region)
cv2.waitKey(0)
cv2.destoryAllWindows()
