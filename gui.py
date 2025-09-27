import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QPushButton, QLabel, QFileDialog
)
from PySide6.QtGui import QPixmap, QImage
import cv2
import numpy as np
from ultralytics import YOLO
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QPushButton, QLabel, QFileDialog, QLineEdit
)
from PySide6.QtGui import QPixmap, QImage
import cv2
import numpy as np
from ultralytics import YOLO
import subprocess
import sys

class PotholeDetectionApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pothole Detection - PySide6 + SUMO")

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QHBoxLayout(central_widget)

        # Left menu (buttons and inputs)
        left_layout = QVBoxLayout()
        self.btn_input = QPushButton("Input Image")
        self.btn_detect = QPushButton("Detection")
        self.btn_run_sumo = QPushButton("Run SUMO Simulation")
        self.btn_exit = QPushButton("Exit")

        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("Enter location (e.g., Berlin, Germany)")
        self.bbox_input = QLineEdit()
        self.bbox_input.setPlaceholderText("Enter bbox (minLon,minLat,maxLon,maxLat)")

        left_layout.addWidget(self.location_input)
        left_layout.addWidget(self.bbox_input)
        left_layout.addWidget(self.btn_input)
        left_layout.addWidget(self.btn_detect)
        left_layout.addWidget(self.btn_run_sumo)
        left_layout.addWidget(self.btn_exit)
        left_layout.addStretch()

        # Right side (images)
        right_layout = QGridLayout()
        self.lbl_input = QLabel("Input Image")
        self.lbl_enhance = QLabel("Enhancement")
        self.lbl_preprocess = QLabel("Preprocess")
        self.lbl_output = QLabel("Output")

        # QLabel styling
        for lbl in [self.lbl_input, self.lbl_enhance, self.lbl_preprocess, self.lbl_output]:
            lbl.setFixedSize(250, 200)
            lbl.setStyleSheet("border: 1px solid black; background: white;")
            lbl.setScaledContents(True)

        right_layout.addWidget(self.lbl_input, 0, 0)
        right_layout.addWidget(self.lbl_enhance, 0, 1)
        right_layout.addWidget(self.lbl_preprocess, 1, 0)
        right_layout.addWidget(self.lbl_output, 1, 1)

        # Detection result
        self.lbl_result = QLabel("DETECTION RESULT: Normal")
        self.lbl_result.setStyleSheet("font-weight: bold; color: red; font-size: 16px;")

        # Add layouts
        main_layout.addLayout(left_layout, 1)
        main_layout.addLayout(right_layout, 3)

        # Bottom result
        main_layout.addWidget(self.lbl_result)

        # Connect buttons
        self.btn_input.clicked.connect(self.load_image)
        self.btn_detect.clicked.connect(self.detect_pothole)
        self.btn_run_sumo.clicked.connect(self.run_sumo_simulation)
        self.btn_exit.clicked.connect(self.close)

        # Placeholder for image
        self.image = None

        # Load YOLO model
        self.model = YOLO('pothole_detector.pt')

    def load_image(self):
        file, _ = QFileDialog.getOpenFileName(self, "Open Image", "", "Images (*.png *.jpg *.bmp)")
        if file:
            self.image = cv2.imread(file)
            self.show_image(self.lbl_input, self.image)

    def detect_pothole(self):
        if self.image is None:
            self.lbl_result.setText("No image loaded!")
            return

        # Enhancement
        enhanced = cv2.convertScaleAbs(self.image, alpha=1.2, beta=30)
        self.show_image(self.lbl_enhance, enhanced)

        # Preprocess (grayscale)
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        self.show_image(self.lbl_preprocess, gray)

        # Output (edges)
        edges = cv2.Canny(gray, 100, 200)
        self.show_image(self.lbl_output, edges)

        # Dummy detection logic
        if np.mean(edges) > 10:  # Example condition
            self.lbl_result.setText("DETECTION RESULT: Pothole Detected")
        else:
            self.lbl_result.setText("DETECTION RESULT: Normal")

        # Run YOLO model prediction
        results = self.model(self.image)

        # Classify risk based on detections
        risk_level = "Normal"
        if results and results[0].boxes:
            boxes = results[0].boxes
            classes = boxes.cls.tolist()
            # Map classes to risk: 0: Normal, 1: Medium risk, 2: Critical risk
            risk_map = {0: "Normal", 1: "Medium Risk", 2: "Critical Risk"}
            # Take the highest risk if multiple
            max_risk = max([risk_map.get(int(cls), "Normal") for cls in classes], key=lambda x: ["Normal", "Medium Risk", "Critical Risk"].index(x))
            risk_level = max_risk

            annotated_img = results[0].plot()
            self.show_image(self.lbl_output, annotated_img)
            self.lbl_result.setText(f"DETECTION RESULT: {risk_level} (YOLO)")
        else:
            self.lbl_result.setText(f"DETECTION RESULT: {risk_level} (YOLO)")

    def run_sumo_simulation(self):
        location = self.location_input.text().strip()
        bbox = self.bbox_input.text().strip()
        if not location or not bbox:
            self.lbl_result.setText("Please enter location and bbox for SUMO simulation.")
            return
        try:
            # Run the sumo simulation script as a subprocess
            subprocess.Popen(['python', 'sumos.py', location, bbox])
            self.lbl_result.setText("SUMO simulation started.")
        except Exception as e:
            self.lbl_result.setText(f"Failed to start SUMO simulation: {e}")

    def show_image(self, label, img):
        if len(img.shape) == 2:
            qimg = QImage(img.data, img.shape[1], img.shape[0], img.strides[0], QImage.Format_Grayscale8)
        else:
            rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            qimg = QImage(rgb_img.data, rgb_img.shape[1], rgb_img.shape[0], rgb_img.strides[0], QImage.Format_RGB888)
        label.setPixmap(QPixmap.fromImage(qimg))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = PotholeDetectionApp()
    win.show()
    sys.exit(app.exec())
