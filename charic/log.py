from datetime import datetime

# 현재 날짜와 시간 가져오기
now = datetime.now()
def log_record(1)
    with open('log.txt', 'a' encoding= utf-8) as f 
        f:write(f"(now) : {i}|n")      
# 기본 출력
print("현재 날짜와 시간:", current_time)

# 포맷팅된 출력
print("포맷팅된 시간:", current_time.strftime("%Y-%m-%d %H:%M:%S")) # 예: 2023-09-27 14:30:45
print("시간만 출력:", current_time.strftime("%H:%M:%S")) # 예: 14:30:45
