# paceup: compute running pace splits for a race

Computes the running splits for a race from the distance and a goal time: even, or with a faster or slower second half. Print the table and take it along.

paceup is one Python file with no dependencies. Copy `paceup.py` anywhere and run it with Python 3.9 or newer.

## Even pace

```sh
$ python3 paceup.py 5k 25:00
average pace 5:00 per km
     km    split  elapsed
   1.00     5:00     5:00
   2.00     5:00    10:00
   3.00     5:00    15:00
   4.00     5:00    20:00
   5.00     5:00    25:00
```

## Faster second half, in miles

Here the second half is run 2 percent faster than the first. A negative number makes it slower.

```sh
$ python3 paceup.py half 1:45:00 --miles --faster 2
average pace 8:01 per mi
     mi    split  elapsed
   1.00     8:05     8:05
   2.00     8:05    16:11
   3.00     8:05    24:16
   4.00     8:05    32:22
   5.00     8:05    40:27
   6.00     8:05    48:33
   7.00     8:01    56:34
   8.00     7:56  1:04:29
   9.00     7:56  1:12:25
  10.00     7:56  1:20:21
  11.00     7:56  1:28:17
  12.00     7:56  1:36:12
  13.00     7:56  1:44:08
  13.11     0:52  1:45:00
```

## Other distances

Besides 5k, 10k, half and marathon, any number of kilometres up to 1000 works.

```sh
$ python3 paceup.py 3 13:30
average pace 4:30 per km
     km    split  elapsed
   1.00     4:30     4:30
   2.00     4:30     9:00
   3.00     4:30    13:30
```

## How it works

With an even pace every split is the goal time divided by the distance. With --faster the time is divided between the two halves so that they differ by that percentage and still add up to the goal, and the pace is constant within each half. A split that crosses the halfway point gets a share of both. The last line covers whatever is left after the last full kilometre or mile, so a half marathon ends with a short one.

## Exit codes

For use in scripts: 0 after a table, 2 when the distance or time cannot be understood.

## Get it

```sh
git clone https://github.com/gomyx/paceup
cd paceup
python3 paceup.py -h
```

## Options

```text
usage: paceup.py [-h] [--miles] [--faster PERCENT] distance time

Compute even, negative or positive running splits for a race from a distance and a goal
time.

positional arguments:
  distance          kilometres, or 5k, 10k, half, marathon
  time              goal time, mm:ss or h:mm:ss

options:
  -h, --help        show this help message and exit
  --miles           one split per mile instead of per kilometre
  --faster PERCENT  second half faster by this much (negative = slower)
```

## Limits

- Splits are rounded to the second for display, so a column can seem to be off by one. The elapsed times are the ones to trust.
- Hills, heat and tired legs are not in the calculation.

## Tests

`tests/run.sh` runs the commands in `tests/cases.txt`, good input and bad, and compares what paceup prints and its exit code with `tests/expected.txt`.

```sh
sh tests/run.sh
```
