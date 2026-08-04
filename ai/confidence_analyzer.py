import cv2
import mediapipe as mp


mp_face = mp.solutions.face_detection


class ConfidenceAnalyzer:

    def __init__(self):

        self.detector = mp_face.FaceDetection(
            model_selection=0,
            min_detection_confidence=0.5
        )

        self.total_frames = 0
        self.detected_frames = 0


    def process(self, frame):

        img = frame.to_ndarray(
            format="bgr24"
        )


        rgb = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )


        result = self.detector.process(rgb)


        self.total_frames += 1


        if result.detections:

            self.detected_frames += 1

            text = "Face Detected"

        else:

            text = "Look At Camera"



        cv2.putText(
            img,
            text,
            (30,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )


        return img



    def get_score(self):

        if self.total_frames == 0:

            return 0


        score = (
            self.detected_frames /
            self.total_frames
        ) * 100


        return round(score,2)



def confidence_message(score):

    if score >=85:

        return (
            "Excellent confidence. "
            "Great camera engagement."
        )


    elif score >=60:

        return (
            "Good confidence. "
            "Improve eye contact."
        )


    else:

        return (
            "Need more practice. "
            "Maintain camera focus."
        )