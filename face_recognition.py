"""
Face Recognition Attendance System
Author: Raja
Created: April 13, 2026
Version: 1.0
"""

import cv2
import numpy as np
from datetime import datetime
import sqlite3
import os

class FaceRecognition:
    def __init__(self):
        """
        Initialize Face Recognition System
        - Project Start Date: April 13, 2026
        - Version: 1.0
        """
        self.cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(self.cascade_path)
        self.db_path = 'attendance.db'
        self.init_database()
        
    def init_database(self):
        """Initialize SQLite database for attendance tracking"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                name TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                date DATE,
                time TIME,
                status TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                email TEXT,
                created_date DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def detect_faces(self, frame):
        """
        Detect faces in frame
        Returns: List of face coordinates
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        return faces
    
    def log_attendance(self, user_id, name):
        """
        Log attendance with timestamp
        Date Format: YYYY-MM-DD
        Time Format: HH:MM:SS
        """
        current_time = datetime.now()
        date_str = current_time.strftime("%Y-%m-%d")
        time_str = current_time.strftime("%H:%M:%S")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO attendance (user_id, name, date, time, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, name, date_str, time_str, 'Present'))
        
        conn.commit()
        conn.close()
        
        print(f"✓ Attendance logged for {name} at {date_str} {time_str}")
    
    def start_camera_feed(self):
        """
        Start real-time camera feed for face recognition
        Press 'q' to quit
        Created: April 13, 2026
        """
        cap = cv2.VideoCapture(0)
        
        print("Face Recognition System Started - April 13, 2026")
        print("Press 'q' to quit")
        
        while True:
            ret, frame = cap.read()
            
            if not ret:
                break
            
            faces = self.detect_faces(frame)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.putText(frame, 'Detecting...', (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
            
            cv2.imshow('Face Recognition ATT System', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("=" * 50)
    print("Face Recognition Attendance System")
    print("Created: April 13, 2026")
    print("=" * 50)
    
    fr_system = FaceRecognition()
    fr_system.start_camera_feed()
