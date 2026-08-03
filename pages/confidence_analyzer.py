import os

# Render OpenGL issue fix
os.environ["LIBGL_ALWAYS_SOFTWARE"] = "1"
os.environ["GLOG_minloglevel"] = "2"


import cv2
import mediapipe as mp


# =========================
# MediaPipe Face Detection
# =========================

mp_face_detection = mp.solutions.face_detection


# =========================
# Confidence Analyzer
# =========================

def analyze_confidence(video_path, duration, progress):

    try:

        face_detector = mp_face_detection.FaceDetection(
            model_selection=0,
            min_detection_confidence=0.5
        )


        # Open uploaded video
        cap = cv2.VideoCapture(video_path)


        if not cap.isOpened():

            return {

                "score": 0,

                "face_detection": 0,

                "message":
                "Unable to open video file."

            }


        fps = cap.get(
            cv2.CAP_PROP_FPS
        )


        if fps <= 0:

            fps = 25


        max_frames = int(
            fps * duration
        )


        total_frames = 0

        detected_frames = 0



        # =========================
        # Analyze Frames
        # =========================

        while cap.isOpened() and total_frames < max_frames:


            ret, frame = cap.read()


            if not ret:

                break



            # Convert BGR -> RGB

            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )


            results = face_detector.process(
                rgb_frame
            )


            if results.detections:

                detected_frames += 1



            total_frames += 1



            # Streamlit progress update

            if progress:

                progress.text(
                    f"Analyzing frames: {total_frames}/{max_frames}"
                )



        cap.release()

        face_detector.close()



        # =========================
        # Calculate Score
        # =========================

        if total_frames == 0:


            return {

                "score": 0,

                "face_detection": 0,

                "message":
                "No frames detected in video."

            }



        face_visibility = int(

            (detected_frames / total_frames)
            * 100

        )


        confidence_score = int(

            face_visibility * 0.9

        )



        if confidence_score >= 80:


            message = (
                "Excellent confidence! "
                "Maintain your eye contact and posture."
            )


        elif confidence_score >= 50:


            message = (
                "Good performance. "
                "Try improving eye contact and facial expressions."
            )


        else:


            message = (
                "Low confidence detected. "
                "Practice speaking clearly and maintain eye contact."
            )



        return {


            "score":
            min(confidence_score,100),


            "face_detection":
            face_visibility,


            "message":
            message

        }



    except Exception as e:


        raise Exception(
            str(e)
        )