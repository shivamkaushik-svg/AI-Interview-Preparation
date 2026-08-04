import cv2
import mediapipe as mp
import math


mp_face_mesh = mp.solutions.face_mesh


class ConfidenceAnalyzer:


    def __init__(self):

        self.total_frames = 0
        self.face_frames = 0
        self.eye_contact_frames = 0

        self.movement_count = 0

        self.prev_x = None
        self.prev_y = None

        self.stability_score = 100


        self.face_mesh = mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )



    def process(self, frame):

        self.total_frames += 1


        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        result = self.face_mesh.process(rgb)



        if result.multi_face_landmarks:


            self.face_frames += 1


            face = result.multi_face_landmarks[0]



            # -------------------------
            # Head Movement Detection
            # -------------------------

            nose = face.landmark[1]


            x = nose.x
            y = nose.y



            if self.prev_x is not None:


                movement = math.sqrt(
                    (x - self.prev_x) ** 2 +
                    (y - self.prev_y) ** 2
                )



                if movement > 0.015:

                    self.movement_count += 1

                    self.stability_score -= 0.3



            self.prev_x = x
            self.prev_y = y




            # -------------------------
            # Eye Contact Detection
            # -------------------------

            left_eye = face.landmark[33]

            right_eye = face.landmark[263]


            eye_center = (

                left_eye.x +

                right_eye.x

            ) / 2



            if 0.40 < eye_center < 0.60:

                self.eye_contact_frames += 1




            cv2.putText(
                frame,
                "Face Detected",
                (30,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )



        else:


            cv2.putText(
                frame,
                "Face Missing",
                (30,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                2
            )


        return frame





    # -------------------------
    # Metrics
    # -------------------------

    def get_metrics(self):


        if self.total_frames == 0:

            return {

                "face":0,
                "eye":0,
                "stability":0,
                "movement":0

            }



        return {


            "face": round(
                (self.face_frames /
                 self.total_frames) * 100,
                2
            ),



            "eye": round(
                (self.eye_contact_frames /
                 self.total_frames) * 100,
                2
            ),



            "stability": round(
                max(self.stability_score,0),
                2
            ),



            "movement": self.movement_count

        }





    # -------------------------
    # Confidence Score
    # -------------------------

    def get_score(self):


        metrics = self.get_metrics()



        score = (

            metrics["face"] * 0.40

            +

            metrics["eye"] * 0.35

            +

            metrics["stability"] * 0.25

        )



        # Avoid fake 100%

        if score > 95:

            score = 92



        return round(
            score,
            2
        )





    # -------------------------
    # AI Feedback
    # -------------------------

    def get_feedback(self):


        metrics = self.get_metrics()

        score = self.get_score()


        feedback = []



        # Face Feedback

        if metrics["face"] >= 95:


            feedback.append(
                "Face visibility is excellent."
            )


        elif metrics["face"] >= 80:


            feedback.append(
                "Face visibility is good but keep your face centered."
            )


        else:


            feedback.append(
                "Improve camera position. Keep your face visible."
            )





        # Eye Contact Feedback


        if metrics["eye"] >= 90:


            feedback.append(
                "Excellent eye contact maintained."
            )


        elif metrics["eye"] >= 75:


            feedback.append(
                "Eye contact is good but try looking at the camera continuously."
            )


        elif metrics["eye"] >= 50:


            feedback.append(
                "Eye contact needs improvement. Avoid looking away while answering."
            )


        else:


            feedback.append(
                "Poor eye contact. Focus on camera during interview."
            )






        # Posture Feedback


        if metrics["stability"] >= 95:


            feedback.append(
                "Very stable posture."
            )


        elif metrics["stability"] >= 80:


            feedback.append(
                "Posture is acceptable, avoid unnecessary movement."
            )


        else:


            feedback.append(
                "Too much head movement detected. Maintain confident posture."
            )







        # Overall Feedback


        if score >= 90:


            feedback.append(
                "Overall performance is excellent. Focus on speaking clarity and confidence."
            )


        elif score >= 70:


            feedback.append(
                "Good performance. Improve eye contact and body language for better results."
            )


        else:


            feedback.append(
                "Needs improvement. Practice more mock interviews."
            )



        return " ".join(feedback)






def confidence_message(analyzer):

    return analyzer.get_feedback()