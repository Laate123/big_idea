# def average(numbers)
#      total = 0
#      for n in numbers:
#          total += n
#      return total / len(numbers)
#  scores = [70, 85, 90]
#  print("The average is " + average(scores))


def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

scores = [70, 85, 90]

print(f"The average is  {average(scores):.2f}")