# Home Energy Monitor - Test Plan

## 1. Purpose

The purpose is to check the
programming, calculations, validation, saving
and loading of the Home Energy Monitor by testing.
In order to know that the program works correctly and there are no faults.

## 2. Test Results

| Test | Input / Action | Expected Result | Final Result | Status |
|---|---|---|---|---|
| 1 | Create Test appliance | Object created and correct name returned | Appliance was successfully created | PASS |
| 2 | 1000W for 2 hours | 2 kWh | Energy calculation returned 2 kWh | PASS |
| 3 | 2 kWh at Rs 10 | Rs 20 | First FAILED since expected value wasn't set correct was Rs25, I corrected it to Rs20, test PASSED | PASS |
| 4 | Enter empty appliance name ("") | Rejected | FAILED since test expected False instead ValueError. I updated and it PASSED | PASS |
| 5 | Negative power | Rejected with ValueError| Expected False then updated test to expect ValueError, test PASSED | PASS |
| 6 | Zero power | Rejected with ValueError | Expected False then updated test to expect ValueError, test PASSED | PASS |
| 7 | Enter 25 hours usage | Rejected above 24 hours with ValueError | Expected False then updated test to expect ValueError, test PASSED | PASS |
| 8 | Negative electricity cost | Rejected with ValueError | Program rejected the negative electricity cost by raising ValueError | PASS |
| 9 | Set fridge compressor factor 1.5 | Rejected with ValueError | Program rejected the compressor factor of 1.5 raising ValueError | PASS |
| 10 | Calculate fridge energy using 150W, 24 hours and compressor factor 0.4| 1.44 kWh | The calculation did return 1.44 kWh successfully | PASS |

## 3. Automated Testing

The automated tests were carried out using Python's unittest framework.

Command used:
python -m unittest test_appliance -v

The test results were recorded after running the command, including all 10 of the tests passed and all of the test failures were resolved.

## 4. Conclusion

The tests done helped to check whether the Home Energy Monitor works correctly with normal, boundary and invalid inputs. During testing, some tests first failed because the expected results did not match the program's actual behaviour. These problems were investigated, corrected and tested again. 
All 10 tests passed after the corrections.