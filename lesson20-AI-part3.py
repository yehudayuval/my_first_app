import cv2

# 1. התחברות למצלמת הרשת
# המספר 0 מייצג את המצלמה הראשונה המחוברת למחשב (לרוב המצלמה המובנית בנייד)
# אם יש למחשב כמה מצלמות (למשל מצלמת USB נוספת), אפשר לשנות ל-1 או 2
cap = cv2.VideoCapture(0)

# בדיקה האם המחשב הצליח להתחבר למצלמה
if not cap.isOpened():
    print("Error: Could not open the webcam. Please check your camera permissions.")
else:
    print("Webcam successfully connected! Make sure the camera window is selected and press 'q' to exit.")

    # 2. לולאת הוידאו - רצה "לנצח" (עד שהמשתמש יעצור אותה)
    while True:
        
        # 3. קריאת "פריים" (תמונה אחת בודדת) מתוך המצלמה
        # הפונקציה מחזירה שני משתנים: 
        # ret - משתנה בוליאני (True/False) שאומר האם הקריאה הצליחה
        # frame - התמונה עצמה (מטריצת הפיקסלים, בדיוק כמו img מהשלבים הקודמים)
        ret, frame = cap.read()

        # אם משום מה המצלמה נותקה או הפסיקה לשדר, נשבור את הלולאה
        if not ret:
            print("Failed to grab frame. Exiting...")
            break

        # --- כאן נוכל בהמשך (בשלב 5) להכניס את ה"מוח" של הבינה המלאכותית ---
        
        # בינתיים, בואו נוכיח שאנחנו מעבדים כל פריים בנפרד
        # נהפוך כל תמונה שעוברת דרך הלולאה לשחור-לבן בזמן אמת!
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 4. הצגת הפריים על המסך
        # נציג את הפריים האפור כדי שהסטודנטים יראו את העיבוד בלייב
        cv2.imshow("Live Webcam - Grayscale (Press 'q' to quit)", gray_frame)

        # 5. מנגנון יציאה (חובה כדי לא לתקוע את המחשב!)
        # cv2.waitKey(1) אומר למחשב לעצור לאלפית שנייה (1 מילי-שנייה). 
        # עצירה זו קריטית כי היא נותנת ל-OpenCV זמן לצייר את החלון וגם קולטת לחיצות מקלדת.
        # ord('q') מתרגם את האות 'q' לקוד האסקי (ASCII) שלה כדי לבדוק התאמה.
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Exit key 'q' pressed. Closing camera...")
            break

    # 6. כיבוי מסודר ושחרור משאבים (קריטי מאוד!)
    # אם לא נכתוב את השורה הזו, המצלמה תישאר תפוסה והנורה הירוקה שלה תישאר דולקת
    cap.release()
    cv2.destroyAllWindows()
