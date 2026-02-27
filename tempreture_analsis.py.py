# Name: Arvind Sharma
# Rollno.: 163
# Assignment: Python Loops & Automation

#--Task 1---
print("===== Task 1: Find Maximum and Minimum =====")

temperatures = [28, 32, 35, 29, 31, 27, 30]

max_temp = 0
min_temp = 0

for temp in temperatures:
    if temp > max_temp:
        max_temp = temp

    if min_temp == 0 or temp < min_temp:
        min_temp = temp

print("Highest Temperature:", max_temp, "°C")
print("Lowest Temperature:", min_temp, "°C")


print("\n===== Task 2: Count Hot Days (>30°C) =====")

hot_days = 0

for temp in temperatures:
    if temp <= 30:
        continue
    hot_days += 1

print("Number of hot days:", hot_days)


print("\n===== Task 3: Stop When Extreme Temperature Found =====")

for temp in temperatures:
    if temp >= 35:
        print("Extreme temperature found:", temp, "°C")
        break
    print("Checked temperature:", temp)