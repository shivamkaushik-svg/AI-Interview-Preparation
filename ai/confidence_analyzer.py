import cv2
import mediapipe as mp
import time
import os


# =================================
# MediaPipe Setup
# =================================

BaseOptions = mp.tasks.BaseOptions

FaceDetector = mp.tasks.vision.FaceDetector

FaceDetectorOptions = mp.tasks.vision.FaceDetectorOptions

RunningMode = mp.tasks.vision.RunningMode



# =================================
# Model Path
# =================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


MODEL_PATH = os.path.join(
    BASE_DIR,
    "face_detector.task"
)


print("MODEL PATH:", MODEL_PATH)
print(
    "MODEL EXISTS:",
    os.path.exists(MODEL_PATH)
)



# =================================
# Confidence Analyzer
# =================================

def analyze_confidence(
        duration=20,
        display=None
):


    # Check model

    if not os.path.exists(MODEL_PATH):

        return {

            "score": 0,

            "face_detection": 0,

            "message":
            "face_detector.task file missing"

        }



    # Create detector

    options = FaceDetectorOptions(

        base_options=BaseOptions(

            model_asset_path=MODEL_PATH

        ),

        running_mode=RunningMode.IMAGE,

        min_detection_confidence=0.5

    )


    detector = FaceDetector.create_from_options(
        options
    )



    camera = cv2.VideoCapture(0)



    if not camera.isOpened():

        return {

            "score":0,

            "face_detection":0,

            "message":
            "Camera not available"

        }



    start_time = time.time()


    total_frames = 0

    detected_frames = 0



    while True:


        ret, frame = camera.read()


        if not ret:

            break



        rgb = cv2.cvtColor(

            frame,

            cv2.COLOR_BGR2RGB

        )



        mp_image = mp.Image(

            image_format=
            mp.ImageFormat.SRGB,

            data=rgb

        )



        result = detector.detect(
            mp_image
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



        # Streamlit display

        if display:


            display.image(

                cv2.cvtColor(

                    frame,

                    cv2.COLOR_BGR2RGB

                )

            )



        if time.time() - start_time >= duration:

            break




    camera.release()



    # Calculate score

    if total_frames > 0:


        score = (

            detected_frames /

            total_frames

        ) * 100


    else:

        score = 0



    return {


        "score":

        round(score,2),



        "face_detection":

        round(score,2),



        "message":

        confidence_message(score)

    }





# =================================
# Feedback
# =================================

def confidence_message(score):


    if score >= 85:


        return (
            "Excellent confidence. "
            "Great camera engagement."
        )



    elif score >= 60:


        return (
            "Good confidence. "
            "Improve eye contact and posture."
        )



    else:


        return (
            "Low confidence. "
            "Practice looking at the camera."
        )