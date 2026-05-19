'''Khi chạy chương trình với test case heart_rate = 135, chương trình sẽ thực hiện theo luồng từ trên xuống dưới
,Các nhánh phía dưới sẽ không được kiểm tra nữa.'''
'''cấu trúc if-elif-else chương trình kiểm tra các điều kiện theo thứ tự từ trên xuống dưới. 
khi gặp điều kiện đầu tiên có kết quả True, chương trình sẽ thực hiện bỏ qua toàn bộ các nhánh elif và else còn lại'''
'''Nguyên nhân khiến khối lệnh RED bị bỏ qua là do lỗi logic trong thứ tự điều kiện'''

print("EMERGENCY TRIAGE SYSTEM")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
print("Triage process completed.")

''''''
