num=int(input(""))
if(num%4==0  and (num%100!=0 or num%400==0) ):
    print(f"leap year:{num}")
else:
    print(f"this is not leap year:{num}")


""" Full Leap Year Rules:
If the year is divisible by 4, it is usually a leap year
→ Example: 2024, 2028, 2032 ✅

BUT — if the year is also divisible by 100, it is not a leap year ❌
→ Example: 1900 is divisible by 100, so not a leap year.

EXCEPTION to the exception — if it’s divisible by 400, then it is a leap year ✅
→ Example: 2000 is divisible by 400, so it is a leap year."""