from multipledispatch import dispatch

# Overloaded function name: calculateScore
@dispatch(int, int, int)
def calculateScore(sixers, fours, singles):
    return sixers * 6 + fours * 4 + singles

@dispatch(int, int, str)
def calculateScore(white, black, red_flag):
    score = white * 2 + black * 1
    if red_flag.strip().lower() == 'yes':
        score += 5
    return score

@dispatch(int, int)
def calculateScore(goals, fouls):
    return goals - fouls


def main():
    # CRICKET
    print("CRICKET:")
    sixers = int(input("Enter the number of sixers: "))
    fours = int(input("Enter the number of fours: "))
    singles = int(input("Enter the number of singles: "))
    print(f"Calculated Score: {calculateScore(sixers, fours, singles)}\n\n")

    # CARROM
    print("CARROM:")
    white = int(input("Enter the number of white coins pocket: "))
    black = int(input("Enter the number of black coins pocket : "))
    red = input("Red Pocket(yes/no): ")
    print(f"Calculated score: {calculateScore(white, black, red)}\n\n")

    # BASKETBALL
    print("BASKETBALL:")
    goals = int(input("Enter the number of goals: "))
    fouls = int(input("Enter the number of fouls: "))
    print(f"Calculated Score: {calculateScore(goals, fouls)}")

if __name__=="__main__":
    main()
