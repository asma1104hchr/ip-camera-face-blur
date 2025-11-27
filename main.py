import cv2
import mediapipe as mp

# URL de la caméra IP
url = 'http://192.168.1.3:8080/video'

# Initialiser face detection
mp_face_detection = mp.solutions.face_detection

# Ouvrir le flux vidéo de la caméra IP
cap = cv2.VideoCapture(url)

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Impossible de lire la frame")
            break
        
        H, W, _ = frame.shape
        
        # Convertir en RGB pour Mediapipe
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Traiter la frame
        results = face_detection.process(frame_rgb)
        
        if results.detections:
            for detection in results.detections:
                location_data = detection.location_data
                bbox = location_data.relative_bounding_box
                
                x1, y1, w, h = bbox.xmin, bbox.ymin, bbox.width, bbox.height
                
                x1 = int(max(x1 * W, 0))
                y1 = int(max(y1 * H, 0))
                w = int(min(w * W, W - x1))
                h = int(min(h * H, H - y1))
                
                # Extraire visage
                face_roi = frame[y1:y1+h, x1:x1+w]
                
                # Flouter visage
                face_roi_blur = cv2.GaussianBlur(face_roi, (51, 51), 30)
                
                # Remplacer dans la frame originale
                frame[y1:y1+h, x1:x1+w] = face_roi_blur
        
        # Afficher la frame avec visages floutés
        cv2.imshow('Caméra IP - Visages floutés', frame)
        
        # Sortir avec 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
