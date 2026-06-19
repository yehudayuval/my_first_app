import cv2

# 1. טעינת התמונה
image_filename = 'images/SBP02007.jpg'
img = cv2.imread(image_filename)

if img is None:
    print(f"Error: Could not read the image '{image_filename}'.")
else:
    # --- תוספת: הקטנת התמונה להתאמה למסך (Preprocessing) ---
    original_height, original_width = img.shape[:2]
    max_display_width = 500 # רוחב מקסימלי שנוח להצגה על רוב המסכים
    
    # נבדוק אם התמונה אכן גדולה מהרוחב המקסימלי שהגדרנו
    if original_width > max_display_width:
        # חישוב יחס ההקטנה (כדי לשמור על הפרופורציות ולא למעוך את התמונה)
        scale_ratio = max_display_width / original_width
        new_width = int(original_width * scale_ratio)
        new_height = int(original_height * scale_ratio)
        
        # הקטנת התמונה בפועל באמצעות cv2.resize
        img = cv2.resize(img, (new_width, new_height))
        print(f"Image resized from {original_width}x{original_height} to {new_width}x{new_height}")
    # ---------------------------------------------------------

    # 2. המרה לגווני אפור (Grayscale)
    # כעת, כשהתמונה קטנה יותר, גם ההמרה וגם זיהוי הפנים ירוצו מהר משמעותית!
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. טעינת ה"קופסה השחורה" (המודל המובנה של OpenCV)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +
                                         'haarcascade_frontalface_default.xml')

    # 4. הפעלת המודל על התמונה האפורה
    faces = face_cascade.detectMultiScale(gray_img, scaleFactor=1.1,minNeighbors=5)

    # 5. בדיקת התוצאות וציור על התמונה הצבעונית (המוקטנת)
    if len(faces) > 0:
        print(f"\nSuccess! The AI found {len(faces)} face(s).")
        
        for (x, y, w, h) in faces:
            print(f"Face located at: X={x}, Y={y}, Width={w}, Height={h}")
            # ציור מלבן ירוק בעובי 3 פיקסלים
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
    else:
        print("\nThe AI could not find any faces in this image.")

    # 6. הצגת התוצאה
    cv2.imshow("AI Face Detection - OpenCV", img)
    print("\nPress any key on the keyboard to close...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
