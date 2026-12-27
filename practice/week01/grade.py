# Write grade(score). It returns "pass", "fail" or "invalid".
# Below 0 or above 100 is invalid. 60 or more is a pass.

def grade(score):
   if score < 0 or score > 100:
      return "invalid"
   if score >= 60:
      return "pass"
   return "fail"



    