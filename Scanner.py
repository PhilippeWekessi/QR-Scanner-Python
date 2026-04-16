import cv2
from pyzbar.pyzbar import decode

def scanner_qr():
    # 1. Initialiser la capture vidéo (0 est généralement la webcam par défaut)
    cap = cv2.VideoCapture(0)
    
    print("Scan en cours... Appuyez sur 'q' pour quitter.")

    while True:
        # Lire l'image de la webcam
        success, frame = cap.read()
        
        if not success:
            break

        # 2. Scanner l'image pour trouver des codes QR
        for code in decode(frame):
            # Extraire les données (en format bytes, donc on décode en utf-8)
            donnees_qr = code.data.decode('utf-8')
            print(f"Contenu détecté : {donnees_qr}")

            # Optionnel : Dessiner un rectangle autour du code sur l'image
            points = code.polygon
            if len(points) > 4: 
                hull = cv2.convexHull(np.array([point for point in points], dtype=np.float32))
                cv2.polylines(frame, [hull.astype(int)], True, (0, 255, 0), 3)
            else:
                import numpy as np
                pts = np.array(points, np.int32)
                cv2.polylines(frame, [pts], True, (0, 255, 0), 3)

        # Afficher la fenêtre de la webcam
        cv2.imshow('Scanner QR Code', frame)

        # Quitter si on appuie sur 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Libérer les ressources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    scanner_qr()