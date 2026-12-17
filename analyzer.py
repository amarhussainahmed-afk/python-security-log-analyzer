from datetime import datetime, timedelta
failed_attempts = {}
with open("security.log", "r") as file:
         content = file.read()
for line in content.splitlines():
      if "LOGIN_FAILED" in line:
         parts = line.split("user=")
         username = parts[1]
         timestamp = line[:19]
         print("failed login:", username, "|time:", timestamp)
         timestamp = datetime.strptime(line[:19], "%Y-%m-%d %H:%M:%S")
         if username in failed_attempts:
                        failed_attempts[username].append(timestamp)
         else:
                     failed_attempts[username] = [timestamp]
print("failed login attempts per user:")
for username, timestamps  in  failed_attempts.items():
    print(username, ":", len(timestamps))
print("\nSuspicious Activity:")
for username, timestamps in failed_attempts.items():
    timestamps.sort()
    for start_time in timestamps:
        end_time = start_time + timedelta(minutes=2)
        attempts_in_window = 0
        for timestamp in timestamps:
            if start_time <= timestamp <= end_time:
               attempts_in_window += 1
        if attempts_in_window >= 5:
            print("ALERT:", username, "had", attempts_in_window,
                  "failed login attempts within two minutes!")
            break
