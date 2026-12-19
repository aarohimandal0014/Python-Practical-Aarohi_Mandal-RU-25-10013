# Question 1 ( Multi-File Log Analyzer & Report Generator - Text File Modes (r/w/a), File Objects & Context Managers)
# Generate a sample server log file (`server.log`) with at least 20 lines containing timestamps, severity levels (`INFO`, `WARNING`, `ERROR`), and messages. Using `with` statements and different file modes, parse the file to count total lines, words, characters, and each severity level; extract the top 5 most frequent words; write a formatted report to `report.txt`; and append an execution timestamp log to `audit.txt`.


# Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter

# Sample Server Log
logs = [
    "2026-12-17 09:00:00 INFO Server started successfully",
    "2026-12-17 09:05:00 INFO User login successful",
    "2026-12-17 09:10:00 WARNING High memory usage detected",
    "2026-12-17 09:15:00 ERROR Database connection failed",
    "2026-12-17 09:20:00 INFO Server running normally",
    "2026-12-17 09:25:00 INFO User logout successful",
    "2026-12-17 09:30:00 WARNING CPU usage is high",
    "2026-12-17 09:35:00 ERROR File not found",
    "2026-12-17 09:40:00 INFO Backup completed successfully",
    "2026-12-17 09:45:00 INFO Server restarted",
    "2026-12-17 09:50:00 WARNING Disk space is low",
    "2026-12-17 09:55:00 ERROR Network connection failed",
    "2026-12-17 10:00:00 INFO User login successful",
    "2026-12-17 10:05:00 INFO Database connected",
    "2026-12-17 10:10:00 WARNING Memory usage is high",
    "2026-12-17 10:15:00 ERROR Server timeout occurred",
    "2026-12-17 10:20:00 INFO Backup completed",
    "2026-12-17 10:25:00 INFO Server running normally",
    "2026-12-17 10:30:00 WARNING CPU temperature high",
    "2026-12-17 10:35:00 ERROR Database connection failed"
]

# Write Server Log
with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

print("Server Log Created Successfully!")

# Read Server Log
with open("server.log", "r") as file:
    data = file.read()

# Count Lines, Words and Characters
lines = data.splitlines()
words = data.split()

total_lines = len(lines)
total_words = len(words)
total_characters = len(data)

# Count Severity Levels
info = 0
warning = 0
error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

# Top 5 Frequent Words
word_list = []

for word in words:
    clean_word = word.lower().strip(".,!?():")
    if clean_word not in ["info", "warning", "error"]:
        word_list.append(clean_word)

frequency = Counter(word_list)
top_words = frequency.most_common(5)

# Display Analysis
print("\n===== LOG ANALYSIS REPORT =====")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)
print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

print("\nTop 5 Frequent Words:")
for word, count in top_words:
    print(word, ":", count)

# Write Report File
with open("report.txt", "w") as file:
    file.write("===== SERVER LOG REPORT =====\n")
    file.write("Total Lines: " + str(total_lines) + "\n")
    file.write("Total Words: " + str(total_words) + "\n")
    file.write("Total Characters: " + str(total_characters) + "\n")

    file.write("\nSeverity Levels:\n")
    file.write("INFO: " + str(info) + "\n")
    file.write("WARNING: " + str(warning) + "\n")
    file.write("ERROR: " + str(error) + "\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(word + " : " + str(count) + "\n")

print("\nReport Generated Successfully!")

# Append Audit Log
with open("audit.txt", "a") as file:
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    file.write("Report executed at: " + timestamp + "\n")

print("Audit Log Updated Successfully!")

# Final Output
print("\n===== GENERATED FILES =====")
print("1. server.log")
print("2. report.txt")
print("3. audit.txt")

# OUTPUT

# ===== LOG ANALYSIS REPORT =====
# Total Lines: 20
# Total Words: 121
# Total Characters: 970
# INFO: 10
# WARNING: 5
# ERROR: 5

# Top 5 Frequent Words:
# 2026-12-17 : 20
# server : 5
# high : 4
# user : 3
# successful : 3

# Report Generated Successfully!
# Audit Log Updated Successfully!

# ===== GENERATED FILES =====
# 1. server.log
# 2. report.txt
# 3. audit.txt