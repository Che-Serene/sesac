from my_funcs import *

li1 = [i for i in range(5)]
li2 = []

def test_even() :
    assert True == is_even(2)
    assert False == is_even(3)
    assert "정수가 아닙니다" == is_even(0.4)
    assert "정수가 아닙니다" == is_even("삼")

def test_mean() :
    assert 2 == get_mean(li1)
    assert "빈 리스트입니다" == get_mean(li2)

def test_max() :
    assert 4 == get_max(li1)
    assert "빈 리스트입니다" == get_max(li2)

def test_min() :
    assert 0 == get_min(li1)
    assert "빈 리스트입니다" == get_max(li2)