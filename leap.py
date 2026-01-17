import sys
def is_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

if__name__="__main__"
print(is_leap(int(sys.argv[1])))