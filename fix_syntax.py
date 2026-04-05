with open("/home/jules/workspace/futebol/01. Soccer Tracker/tracker/tracker.py", "r") as f:
    content = f.read()

# Fix the duplicate return frame and syntax error around line 240
import re
content = re.sub(r'return frame\n        cv2\.addWeighted\(overlay', r'cv2.addWeighted(overlay', content)

with open("/home/jules/workspace/futebol/01. Soccer Tracker/tracker/tracker.py", "w") as f:
    f.write(content)
