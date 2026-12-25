# Chapter 2 - decompose total seconds into hours/minutes/seconds (GMT)
import time

total_seconds = int(time.time())
second = total_seconds % 60
minute = (total_seconds // 60) % 60
hour = (total_seconds // 3600) % 24
print("Current GMT time:", hour, ":", minute, ":", second)
