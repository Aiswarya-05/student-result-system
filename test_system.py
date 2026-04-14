from result_system import *

# BLACK BOX TESTING (input-output testing)

def test_total():
    assert calculate_total([10, 20, 30]) == 60

def test_percentage():
    assert calculate_percentage(300, 3) == 100

def test_grade_A():
    assert assign_grade(95) == "A"

def test_grade_F():
    assert assign_grade(30) == "F"


# WHITE BOX TESTING (checking all branches)

def test_grade_B():
    assert assign_grade(80) == "B"

def test_grade_C():
    assert assign_grade(65) == "C"

def test_grade_D():
    assert assign_grade(45) == "D"