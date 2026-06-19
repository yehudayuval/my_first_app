import cv2

# 1. הכנת ה"קופסה השחורה" מראש (מחוץ ללולאה!)
# אנחנו טוענים את המודל פעם אחת בלבד בזיכרון, כדי לא להעמיס על המחשב
# מודל זה מאומן לזהות פנים שמסתכלות ישר למצלמה
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +
                                     'haarcascade_frontalface_default.xml')

# 2. התחברות למצלמת הרשת
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open the webcam.")
else:
    print("AI Live Face Detection Started!")
    print("Make sure the camera window is selected and press 'q' to exit.")

    # 3. לולאת הוידאו
    while True:
        # קריאת הפריים הנוכחי
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame. Exiting...")
            break

        # --- תחילת שלב הבינה המלאכותית ---
        
        # המרה לגווני אפור (המודל רץ מהר יותר ומדויק יותר על שחור-לבן)
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # הפעלת המודל לחיפוש פנים בפריים האפור הנוכחי
        # scaleFactor=1.1, minNeighbors=5 הם פרמטרים שמאזנים בין מהירות לדיוק
        faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5)

        # לולאה שעוברת על כל הפרצופים שהמודל מצא באלפית השנייה הזו
        for (x, y, w, h) in faces:
            # ציור מלבן ירוק (BGR: 0, 255, 0) סביב הפנים
            # שים לב שאנחנו מציירים על הפריים הצבעוני המקורי (frame) ולא על האפור!
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
            
            # תוספת נחמדה: כתיבת טקסט מעל המלבן
            cv2.putText(frame, 'Face Detected', (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        # --- סוף שלב הבינה המלאכותית ---

        # 4. הצגת הפריים (הצבעוני, הכולל כעת את הציורים) למשתמש
        cv2.imshow("Live AI Face Detection", frame)

        # 5. מנגנון יציאה
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Exit key pressed. Closing...")
            break

    # 6. שחרור משאבים בסיום הלולאה
    cap.release()
    cv2.destroyAllWindows()
