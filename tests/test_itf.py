import sys; sys.path.append(".") #lets python find the src folder
from src.ingest.itf import parse_line, ra_to_degrees, dec_to_degrees, date_to_mjd, coord_issues #imports the function under test


#the below are my text fixtures, inputs that I already know the corret outcome of
GOOD = "     /7239   4C2015 05 23.30928 11 55 25.17 -01 46 36.9          23.7 z1     T09"
SHORT = "0002I"

#the below runs the program on the "good" line.
rec = parse_line(GOOD)
assert rec is not None, "good line was rejected"

#the below ensures that the values we received from calling the parser function fit what they should be with the good line
assert rec["obscode"] == "T09", f"obscode wrong: {rec['obscode']}"
assert rec["desig"] == "/7239", f"desig wrong: {rec['desig']}"

assert parse_line(SHORT) is None, "short line was not rejected" #ensures that the short line was successfully rejected

print("set 1 done")

CONT = "0002IK19Q040  s2019 09 13.5327581 +   10.2502 + 5112.0801 + 4988.3508   ~01XrC53"
assert parse_line(CONT) is None, "continuation line was not rejected."

#for testing my string to numerical functions
def test_ra_conversion():
    assert abs(ra_to_degrees("12 34 56.78") - 188.73658) < 0.0001
def test_dec_sign():
    assert dec_to_degrees("-00 30 00.0") == -0.5
def test_dec_positive():
    assert abs(dec_to_degrees("+41 16 09.0") - 41.269167) < 0.0001 #you should never compare decimals with ==, abs() instead gives the size of the gap, ignoring sign
def test_mjd():
    assert abs(date_to_mjd("2025 05 08.34567") - 60803.34567) < 0.00001

print("set 2 done")

L309_LONG = "     BD0002  1C2003 09 24.23835522 34 32.556-18 29 26.03         22.3 Ro     309"
L309_OK = "     /00Sa2C*4C2000 09 05.26615 00 30 17.99 -03 33 31.5          22.6 R      309"
C_LINE = "     /95U51A  c1995 10 24.24879 01 25 52.56 +10 23 41.8          20.9 Vi     691"
LONG_470 = "     /9230    C2020 10 20.81777778 23 22.58 -11 02 45.1          16.6 VV     470"

def test_309_long_date_dropped(): # a real 309 long-date lines must be skipped, even though its hours look normal
    assert parse_line(L309_LONG) is None
def test_309_normal_kept(): # a normal 309 line must be kept, so only the broken 309 lines get removed
    assert parse_line(L309_OK) is not None
def test_lowercase_c_kept(): #a lowercase c line must be kept, becayse onl s, v, and r second lines are skipped
    assert parse_line(C_LINE) is not None
def test_impossible_hours_rejected(): #my july line with 78 in the hours spot must be skipped, now that the old long-date "rescue" is gone
    assert parse_line(LONG_470) is None
def test_mag_saved(): #good line's magnitude must cume though as "23.7", proving its read from the right columns
    assert parse_line(GOOD)["mag_str"] == "23.7"
def test_odd_dec_lines(): # my Dec with 4 pieces must have at least one problem, and my Dec with 81 minutes must be flagged with the dec_min problem
    assert coord_issues("12 00 00.00", "+13 04 39 8")
    assert "dec_min" in coord_issues("12 00 00.00", "-03 81 27.7")