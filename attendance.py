"""
Attendance Management Module
Face Recognition System
Created: April 13, 2026
Code Version: 1.0
"""

import sqlite3
from datetime import datetime, timedelta
from config import DATE_FORMAT, TIME_FORMAT, DATETIME_FORMAT

class AttendanceManager:
    """
    Manages attendance records with timestamps
    Created: April 13, 2026
    """
    
    def __init__(self, db_path="attendance.db"):
        self.db_path = db_path
        self.creation_date = "2026-04-13"
    
    def add_user(self, user_id, name, email=None):
        """
        Add new user to system
        Date Logged: Current Date
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        created_date = datetime.now().strftime(DATETIME_FORMAT)
        
        try:
            cursor.execute('''
                INSERT INTO users (user_id, name, email, created_date)
                VALUES (?, ?, ?, ?)
            ''', (user_id, name, email, created_date))
            
            conn.commit()
            print(f"✓ User '{name}' added on {created_date}")
            return True
        
        except sqlite3.IntegrityError:
            print(f"✗ User ID '{user_id}' already exists")
            return False
        
        finally:
            conn.close()
    
    def mark_attendance(self, user_id, status="Present"):
        """
        Mark attendance for user
        Status: Present, Absent, Late
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        current_date = datetime.now().strftime(DATE_FORMAT)
        current_time = datetime.now().strftime(TIME_FORMAT)
        
        try:
            cursor.execute('''
                SELECT name FROM users WHERE user_id = ?
            ''', (user_id,))
            result = cursor.fetchone()
            
            if result:
                name = result[0]
                cursor.execute('''
                    INSERT INTO attendance (user_id, name, date, time, status)
                    VALUES (?, ?, ?, ?, ?)
                ''', (user_id, name, current_date, current_time, status))
                
                conn.commit()
                print(f"✓ {status} marked for {name} at {current_date} {current_time}")
                return True
            else:
                print(f"✗ User ID '{user_id}' not found")
                return False
        
        finally:
            conn.close()
    
    def get_attendance_report(self, date=None, user_id=None):
        """
        Generate attendance report
        Date Format: YYYY-MM-DD
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if date is None:
            date = datetime.now().strftime(DATE_FORMAT)
        
        query = "SELECT * FROM attendance WHERE date = ?"
        params = [date]
        
        if user_id:
            query += " AND user_id = ?"
            params.append(user_id)
        
        query += " ORDER BY time ASC"
        
        try:
            cursor.execute(query, params)
            records = cursor.fetchall()
            return records
        
        finally:
            conn.close()
    
    def get_daily_summary(self, date=None):
        """
        Get daily attendance summary
        Report Generated: Current Date and Time
        """
        if date is None:
            date = datetime.now().strftime(DATE_FORMAT)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        query = """
            SELECT status, COUNT(*) as count FROM attendance 
            WHERE date = ? 
            GROUP BY status
        """
        
        try:
            cursor.execute(query, (date,))
            results = cursor.fetchall()
            
            summary = {
                'date': date,
                'report_generated': datetime.now().strftime(DATETIME_FORMAT),
                'status_counts': {}
            }
            
            for status, count in results:
                summary['status_counts'][status] = count
            
            return summary
        
        finally:
            conn.close()
    
    def get_weekly_report(self, end_date=None):
        """
        Generate weekly attendance report
        Week Range: Last 7 days from end_date
        """
        if end_date is None:
            end_date = datetime.now()
        else:
            end_date = datetime.strptime(end_date, DATE_FORMAT)
        
        start_date = end_date - timedelta(days=7)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        query = """
            SELECT date, status, COUNT(*) as count FROM attendance 
            WHERE date BETWEEN ? AND ? 
            GROUP BY date, status 
            ORDER BY date ASC
        """
        
        try:
            cursor.execute(query, 
                         (start_date.strftime(DATE_FORMAT), 
                          end_date.strftime(DATE_FORMAT)))
            results = cursor.fetchall()
            return results
        
        finally:
            conn.close()
    
    def export_attendance_csv(self, filename="attendance_export.csv", date=None):
        """
        Export attendance to CSV
        Created: April 13, 2026
        Export Format: CSV
        """
        import csv
        
        if date is None:
            date = datetime.now().strftime(DATE_FORMAT)
        
        records = self.get_attendance_report(date)
        
        try:
            with open(filename, 'w', newline='') as csvfile:
                fieldnames = ['ID', 'User ID', 'Name', 'Date', 'Time', 'Status']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for record in records:
                    writer.writerow({
                        'ID': record[0],
                        'User ID': record[1],
                        'Name': record[2],
                        'Date': record[4],
                        'Time': record[5],
                        'Status': record[6]
                    })
            
            print(f"✓ Attendance exported to {filename}")
            return True
        
        except Exception as e:
            print(f"✗ Export failed: {str(e)}")
            return False


if __name__ == "__main__":
    print("Attendance Management System")
    print("Created: April 13, 2026")
    print("=" * 50)
    
    manager = AttendanceManager()
    print(f"System Initialized - {datetime.now().strftime(DATETIME_FORMAT)}")
