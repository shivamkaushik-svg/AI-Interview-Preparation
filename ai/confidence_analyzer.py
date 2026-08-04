import cv2
import mediapipe as mp
import time


# ==============================
# MediaPipe Setup
# ==============================

mp_face_detection = mp.solutions.face_detection


# ==============================
# Confidence Analyzer
# ==============================

def analyze_confidence(
    duration=20,
    display=None
):

    face_detector = mp_face_detection.FaceDetection(
        model_selection=0,
        min_detection_confidence=0.5
    )


    camera = cv2.VideoCapture(0)


    if not camera.isOpened():

        return {

            "score":0,
            "face_detection":0,
            "message":"Camera not available"

        }



    start_time = time.time()


    total_frames = 0
    detected_frames = 0



    while True:


        ret, frame = camera.read()


        if not ret:
            break



        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        result = face_detector.process(
            rgb_frame
        )



        total_frames += 1



        if result.detections:

            detected_frames += 1

            text = "Face Detected"

        else:

            text = "Look at Camera"



        cv2.putText(
            frame,
            text,
            (30,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )



        if display:

            display.image(
                cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                ),
                channels="RGB"
            )



        if time.time()-start_time >= duration:

            break



    camera.release()

    face_detector.close()



    # ==============================
    # Score Calculation
    # ==============================


    if total_frames > 0:

        face_score = (
            detected_frames /
            total_frames
        ) * 100

    else:

        face_score = 0



    confidence_score = round(
        face_score,
        2
    )



    return {


        "score":
        confidence_score,


        "face_detection":
        round(face_score,2),


        "message":
        confidence_message(
            confidence_score
        )

    }




# ==============================
# Feedback Generator
# ==============================


def confidence_message(score):


    if score >= 85:

        return (
            "Excellent confidence. "
            "Great camera engagement and posture."
        )


    elif score >= 60:

        return (
            "Good confidence. "
            "Improve eye contact and facial expressions."
        )


    else:

        return (
            "Low confidence. "
            "Practice looking at the camera regularly."
        )