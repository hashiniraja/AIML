"""
Main Application Entry Point
Face Recognition Attendance System
Created: April 13, 2026
Version: 1.0
"""

from face_recognition import FaceRecognition
from datetime import datetime

def main():
    """
    Application Entry Point
    Project Start Date: April 13, 2026
    """
    print("\n" + "="*60)
    print("  FACE RECOGNITION ATTENDANCE TRACKING SYSTEM")
    print("="*60)
    print(f"Application Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Project Created: April 13, 2026")
    print("="*60 + "\n")
    
    try:
        # Initialize Face Recognition System
        fr = FaceRecognition()
        print("✓ Face Recognition System Initialized Successfully")
        print("✓ Database Connection Established")
        print("✓ Camera Module Ready\n")
        
        # Start monitoring
        print("Starting real-time face recognition...\n")
        fr.start_camera_feed()
        
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        print("Failed to start Face Recognition System")
    finally:
        print(f"\nApplication Closed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60 + "\n")

if __name__ == "__main__":
    main()
