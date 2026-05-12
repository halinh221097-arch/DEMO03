# 計算一年有多少秒

# 定義時間單位
seconds_per_minute = 60
minutes_per_hour = 60
hours_per_day = 24
days_per_year = 365

# 計算一年的秒數
seconds_per_year = seconds_per_minute * minutes_per_hour * hours_per_day * days_per_year

print(f"一年有 {seconds_per_year:,} 秒")

# 也可以顯示閏年的情況
days_per_leap_year = 366
seconds_per_leap_year = seconds_per_minute * minutes_per_hour * hours_per_day * days_per_leap_year

print(f"閏年有 {seconds_per_leap_year:,} 秒")

# 顯示計算過程
print(f"\n計算過程：")
print(f"60 秒/分 × 60 分/小時 × 24 小時/天 × 365 天/年 = {seconds_per_year:,} 秒")
