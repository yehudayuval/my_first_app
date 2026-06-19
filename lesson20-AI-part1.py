import cv2

# 1. הגדרת נתיב התמונה וטעינתה
# מכיוון שהתמונה והקוד באותה תיקייה, מספיק לכתוב רק את שם הקובץ
image_filename = 'images/dog.jpg'
img = cv2.imread(image_filename)

# בדיקת תקינות - נוודא שהמחשב באמת מצא והצליח לקרוא את התמונה
if img is None:
    print(f"Error: Could not read the image '{image_filename}'. Please check the file name and location.")
else:
    # 2. הוכחה שהתמונה היא מטריצה של מספרים
    print("Image loaded successfully!")
    
    # הדפסת מימדי התמונה: (גובה, רוחב, ערוצי צבע - בד"כ 3 ערוצים ל-RGB)
    ##print("Image shape (Height, Width, Channels):", img.shape)
    
    # נדפיס רק חתיכה קטנטנה של פיקסלים (השורה הראשונה והשנייה) כדי לא להציף את המסך
    ##print("\nA peek at the pixel matrix (numbers from 0 to 255):")
    ##print(img[0:2, 0:2])

    # חילוץ הגובה והרוחב מתוך המאפיין shape
    height = img.shape[0]
    width = img.shape[1]
    print(f"Image shape: Height={height}, Width={width}")
    
    # חישוב נקודת האמצע של התמונה
    # אנחנו משתמשים בפעמיים חילוק (//) כדי לקבל מספר שלם (Integer), כי אין פיקסל וחצי
    center_y = height // 2
    center_x = width // 2
    
    # נחתוך קובייה של 4x4 פיקסלים (סך הכל 16 פיקסלים) בדיוק מהאמצע
    # ניקח 2 פיקסלים אחורה ו-2 פיקסלים קדימה מנקודת האמצע
    print("\nA peek at the center pixel matrix (16 pixels with BGR colors):")
    center_pixels = img[center_y-2 : center_y+2, center_x-2 : center_x+2]
    print(center_pixels)    

    # 3. הצגת התמונה המקורית בחלון על המסך
    # הפונקציה מקבלת שני פרמטרים: שם החלון, והמשתנה של התמונה
    cv2.imshow("Original Color Image", img)

    # 4. עיבוד ראשוני: המרה לגווני אפור (Grayscale)
    # שינוי מצבע מלא (BGR) לאפור מקטין את כמות המידע לשליש, מה שמקל על מודלים של בינה מלאכותית בהמשך
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # הצגת התמונה שעברה עיבוד בחלון נוסף
    cv2.imshow("Processed Grayscale Image", gray_img)

    # 5. השהיית התוכנית כדי שהחלונות לא ייסגרו מיד
    print("\nPress any key on the keyboard to close the image windows...")
    cv2.waitKey(0) # המספר 0 אומר למחשב להמתין לנצח עד שהמשתמש ילחץ על מקש
    cv2.destroyAllWindows() # סגירה נקייה של כל החלונות שנפתחו
