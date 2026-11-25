import argparse
import importlib
import os
import sys

from sorting_techniques import *


def main():
    parser = argparse.ArgumentParser()

    # Sorting techniques
    parser.add_argument(
        "sorting_technique",
        type=str,
        nargs=1,
        choices=[
            "Bubble_sort",
            "Insertion_sort",
            "Selection_sort",
            "Quick_sort",
            "Merge_sort",
        ],
        default="Merge_sort",
        help="Sorting techniques to sort the array",
    )
    group = parser.add_mutually_exclusive_group()

    # array
    parser.add_argument(
        "array",
        type=list,
        help="Provide an array of integer to be sorted.",
    )

    # arrays
    group.add_argument(
        "-a",
        "--arr",
        type=list,
        nargs="*",
        help="Use this optional argument for sorting more than one array.",
    )

    #
    parser.add_argument(
        "-p",
        "--path",
        type=str,
        nargs=1,
        default="D:\Dsa_Journey\dsa-python\projects\Month1_Sorting_Visualizer\sorting_techniques.py",
        help="Provide the path to the python file from where we are going to import the sorting function",
    )

    args = parser.parse_args()


main()
