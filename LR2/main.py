import os
import geometric_lib.circle as circle
import geometric_lib.square as square

def main():
    r = int(os.environ.get("CIRCLE_RADIUS"))
    a = int(input("Square area: "))

    print(f"Circle area (r = {r}): {circle.area(r)}")
    print(f"Circle area (r = {r}): {circle.perimeter(r)}")
    print(f"Square area (a = {a}): {square.area(a)}")
    print(f"Square area (a = {a}): {square.perimeter(a)}")

if __name__ == "__main__":
    main()
