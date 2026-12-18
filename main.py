#20 вариант задание Морозов б пин ии 26 16 
# Флаг --unmatched задаётся через action="store_true".
# Для обоих параметров со списками: type=int, nargs="+", required=True.
import argparse
from ast import arg
from multiprocessing import process
import sys

stock = []
orders = []

def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()


def solve(ord):
    remaining = []
    missing = []
    combined = []
    i = j = c = 0
    while i < len(stock) and j < len(ord):
        if stock[i] < ord[j]:
            remaining.append(stock[i])
            i += 1
        elif stock[i] > ord[j]:
            missing.append(ord[j])
            j += 1
        else:
            combined.append(stock[i])
            i += 1
            j += 1
    return remaining, c, missing, combined
    
def main(): 
    parser = argparse.ArgumentParser()
    parser.add_argument("--stock", type=int, nargs="+", required=True, help="товары на складе")
    parser.add_argument("--orders", type=int, nargs="+", required=True, help="заказы")
    parser.add_argument("--unmatched", action="store_true", help="то что осталось и недостало")


    print_list(remaining)
    print(count)

    if args.unmatched:
        print_list(missing)
        print_list(combined)


if __name__ == "__main__":
    sys.exit(main())