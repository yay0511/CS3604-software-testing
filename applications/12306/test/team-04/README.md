# Team 04 fault-revealing tests

## Team members

- liuyuxin
- wangyingzhu
- luoweixi

## Test cases

- [White-box 01 — invalid registration gender](white-box-01.md)
- [White-box 02 — invalid registration nationality](white-box-02.md)
- [White-box 03 — invalid passenger type](white-box-03.md)
- [White-box 04 — invalid booking ticket type](white-box-04.md)
- [White-box 05 — repeated payment](white-box-05.md)
- [White-box 06 — repeated cancellation](white-box-06.md)

## Running the evidence

From `applications/12306/test/team-04/`, run:

```sh
python3 run_fault_tests.py
```

The script uses an in-memory SQLite database and the application's public backend `dispatch` entry. It creates fresh scenario data for every check and does not modify application files or baseline tests. The captured output is in [evidence.log](evidence.log).
