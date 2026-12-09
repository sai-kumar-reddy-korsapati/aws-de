from lib import *

G = "Coding: dates &amp; times"

P("dt-days-between", G, "Days, hours and weeks between two dates", "E",
  "Given two date strings in <code>DD-MM-YYYY</code> format, return the number of days between them (always positive), and the full weeks.",
  io=[("Input", "'09-12-2026', '01-03-2027'"), ("Output", "82 days, 11 weeks")],
  sols=[S("pythonic", "strptime + subtraction", '''
from datetime import datetime
def days_between(a, b, fmt="%d-%m-%Y"):
    d1, d2 = datetime.strptime(a, fmt).date(), datetime.strptime(b, fmt).date()
    return abs((d2 - d1).days)
n = days_between("09-12-2026", "01-03-2027")
print(n, "days,", n // 7, "weeks")
t1 = datetime(2026, 12, 9, 22, 15); t2 = datetime(2026, 12, 11, 6, 45)
print((t2 - t1).total_seconds() / 3600, "hours")
''', "O(1)", "O(1)")],
  fu=[("Count only weekdays between them?", "See <a href='#dt-business-days'>business days</a>.")])

P("dt-age", G, "Age in years from a date of birth", "E",
  "Compute exact age in completed years on a given day. Handle birthdays later in the year and 29 February.",
  io=[("Input", "dob 1998-10-12, today 2026-12-09"), ("Output", "28")],
  trap="<code>(today - dob).days // 365</code> drifts by a day around birthdays because of leap years.",
  sols=[S("brute", "Days / 365.25 (approximate)", '''
from datetime import date
dob, today = date(1998, 10, 12), date(2026, 12, 9)
print((today - dob).days // 365, int((today - dob).days / 365.25))
''', "O(1)", "O(1)"),
  S("optimal", "Compare (month, day) tuples", '''
from datetime import date
def age(dob, today):
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
print(age(date(1998, 10, 12), date(2026, 12, 9)))
print(age(date(2000, 2, 29), date(2027, 2, 28)), age(date(2000, 2, 29), date(2027, 3, 1)))
print(age(date(1998, 12, 10), date(2026, 12, 9)))
''', "O(1)", "O(1)", why="The tuple comparison is True (1) when this year's birthday hasn't happened yet.")])

P("dt-range", G, "Generate a range of dates", "E",
  "Generate every date from start to end inclusive, and every month start between two dates. Used for backfills and calendar tables.",
  io=[("Input", "2026-12-29 to 2027-01-02"), ("Output", "['2026-12-29', '2026-12-30', '2026-12-31', '2027-01-01', '2027-01-02']")],
  sols=[S("optimal", "timedelta loop as a generator", '''
from datetime import date, timedelta
def date_range(start, end, step=1):
    d = start
    while d <= end:
        yield d
        d += timedelta(days=step)
print([d.isoformat() for d in date_range(date(2026, 12, 29), date(2027, 1, 2))])
def month_starts(start, end):
    y, m = start.year, start.month
    while date(y, m, 1) <= end:
        yield date(y, m, 1)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
print([d.isoformat() for d in month_starts(date(2026, 11, 15), date(2027, 2, 1))])
''', "O(days)", "O(1)")])

P("dt-month-end", G, "Last day of the month, add months", "M",
  "Return the last day of a date's month. Then add n months to a date, clamping to the month end (Jan 31 + 1 month = Feb 28/29).",
  io=[("Input", "2028-02-10; 2027-01-31 + 1 month"), ("Output", "2028-02-29; 2027-02-28")],
  sols=[S("better", "First of next month minus one day", '''
from datetime import date, timedelta
def month_end(d):
    nxt = date(d.year + (d.month == 12), d.month % 12 + 1, 1)
    return nxt - timedelta(days=1)
print(month_end(date(2028, 2, 10)), month_end(date(2026, 12, 9)))
''', "O(1)", "O(1)"),
  S("optimal", "calendar.monthrange, and add_months", '''
import calendar
from datetime import date
def month_end(d):
    return d.replace(day=calendar.monthrange(d.year, d.month)[1])
def add_months(d, n):
    total = d.year * 12 + (d.month - 1) + n
    y, m = divmod(total, 12)
    m += 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))
print(month_end(date(2028, 2, 10)))
print(add_months(date(2027, 1, 31), 1), add_months(date(2026, 12, 9), 3), add_months(date(2026, 3, 31), -1))
''', "O(1)", "O(1)")])

P("dt-parse-formats", G, "Parse dates that arrive in many formats", "M",
  "A source sends dates like <code>2026-12-09</code>, <code>09/12/2026</code>, <code>Dec 9, 2026</code>, <code>20261209</code> and junk. Normalise to ISO; return None for junk and report it.",
  io=[("Input", "['2026-12-09', '09/12/2026', 'Dec 9, 2026', '20261209', '31/02/2026', 'n/a']"), ("Output", "4 parsed, 2 rejected")],
  clarify=["Is 09/12/2026 day-first (India/UK) or month-first (US)? Never guess: agree it per source."],
  sols=[S("optimal", "Try known formats in order", '''
from datetime import datetime
FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y", "%Y%m%d", "%d-%b-%Y"]
def parse_date(s):
    s = (s or "").strip()
    for fmt in FORMATS:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None
raw = ["2026-12-09", "09/12/2026", "Dec 9, 2026", "20261209", "31/02/2026", "n/a"]
parsed = {s: parse_date(s) for s in raw}
for s, d in parsed.items():
    print(f"{s!r:15} -> {d}")
print(sum(d is not None for d in parsed.values()), "parsed,", sum(d is None for d in parsed.values()), "rejected")
''', "O(n·f)", "O(n)")],
  say_="“I keep an explicit list of allowed formats per source and try them in order, returning None and counting rejects rather than crashing the job. strptime also validates impossible dates like 31 February. I'd never let a library guess day-first versus month-first.”")

P("dt-tz", G, "Convert timestamps between time zones", "M",
  "Event times arrive as naive strings in IST. Convert them to UTC for storage and to New York time for a report. Show the daylight-saving effect.",
  io=[("Input", "'2026-12-09 18:30:00' IST"), ("Output", "2026-12-09 13:00:00+00:00 UTC; 08:00 in New York")],
  sols=[S("optimal", "zoneinfo: attach with replace, convert with astimezone", '''
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
IST, NY = ZoneInfo("Asia/Kolkata"), ZoneInfo("America/New_York")
def ist_to_utc(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=IST).astimezone(timezone.utc)
u = ist_to_utc("2026-12-09 18:30:00")
print(u, u.astimezone(NY).strftime("%H:%M %Z"))
summer = ist_to_utc("2026-07-09 18:30:00")
print(summer.astimezone(NY).strftime("%H:%M %Z"), "(daylight saving: UTC-4)")
print(int(u.timestamp()))
''', "O(1)", "O(1)")],
  trap="<code>replace(tzinfo=...)</code> attaches a zone without changing the clock time; <code>astimezone()</code> converts. Calling <code>astimezone()</code> on a naive datetime assumes the machine's local zone, which differs between your laptop and Glue.")

P("dt-business-days", G, "Business days between dates, add business days", "M",
  "Count weekdays (Mon–Fri) between two dates, excluding a holiday list, and add n business days to a date.",
  io=[("Input", "2026-12-21 to 2026-12-31, holiday 2026-12-25"), ("Output", "8")],
  sols=[S("brute", "Walk every day", '''
from datetime import date, timedelta
def business_days(start, end, holidays=()):
    hol = set(holidays)
    n, d = 0, start
    while d <= end:
        if d.weekday() < 5 and d not in hol:
            n += 1
        d += timedelta(days=1)
    return n
def add_business_days(d, n, holidays=()):
    hol = set(holidays)
    while n > 0:
        d += timedelta(days=1)
        if d.weekday() < 5 and d not in hol:
            n -= 1
    return d
print(business_days(date(2026, 12, 21), date(2026, 12, 31), [date(2026, 12, 25)]))
print(add_business_days(date(2026, 12, 24), 2, [date(2026, 12, 25)]))
''', "O(days)", "O(holidays)"),
  S("optimal", "Whole weeks in O(1), then the remainder", '''
from datetime import date, timedelta
def business_days(start, end, holidays=()):
    days = (end - start).days + 1
    weeks, rest = divmod(days, 7)
    n = weeks * 5 + sum((start.weekday() + i) % 7 < 5 for i in range(rest))
    return n - sum(1 for h in set(holidays) if start <= h <= end and h.weekday() < 5)
print(business_days(date(2026, 12, 21), date(2026, 12, 31), [date(2026, 12, 25)]))
print(business_days(date(2026, 1, 1), date(2026, 12, 31)))
''', "O(holidays)", "O(holidays)")])

P("dt-bucket", G, "Group timestamps into hourly / 15-minute buckets", "M",
  "Count events per hour and per 15-minute window, and include empty buckets as 0.",
  io=[("Input", "['10:05', '10:14', '10:16', '10:59', '12:01'] on 2026-12-09"), ("Output", "10:00 → 4, 11:00 → 0, 12:00 → 1")],
  sols=[S("optimal", "Truncate, count, then fill gaps", '''
from collections import Counter
from datetime import datetime, timedelta
ts = [datetime(2026, 12, 9, 10, 5), datetime(2026, 12, 9, 10, 14), datetime(2026, 12, 9, 10, 16),
      datetime(2026, 12, 9, 10, 59), datetime(2026, 12, 9, 12, 1)]
hourly = Counter(t.replace(minute=0, second=0, microsecond=0) for t in ts)
start, end = min(hourly), max(hourly)
h = start
while h <= end:
    print(h.strftime("%H:%M"), hourly.get(h, 0))
    h += timedelta(hours=1)
def floor_to(t, minutes):
    return t - timedelta(minutes=t.minute % minutes, seconds=t.second, microseconds=t.microsecond)
print(sorted((k.strftime("%H:%M"), v) for k, v in Counter(floor_to(t, 15) for t in ts).items()))
''', "O(n + buckets)", "O(buckets)")])

P("dt-week-start", G, "Week start, ISO week and quarter", "E",
  "For a date, return the Monday of its week, the Sunday-start week, the ISO year-week label and the quarter.",
  io=[("Input", "2026-12-09 (a Wednesday)"), ("Output", "Mon 2026-12-07, Sun 2026-12-06, '2026-W50', Q4")],
  sols=[S("pythonic", "weekday(), isocalendar()", '''
from datetime import date, timedelta
d = date(2026, 12, 9)
monday = d - timedelta(days=d.weekday())
sunday = d - timedelta(days=(d.weekday() + 1) % 7)
iso = d.isocalendar()
print(monday, sunday, f"{iso.year}-W{iso.week:02d}", f"Q{(d.month - 1) // 3 + 1}")
print(date(2027, 1, 1).isocalendar())        # Jan 1 can belong to the previous ISO year
''', "O(1)", "O(1)")],
  trap="ISO weeks start on Monday and week 1 is the week containing the first Thursday, so 1 January 2027 is in ISO week 53 of 2026. Use <code>iso.year</code>, not <code>d.year</code>, for week labels.")

P("dt-missing-dates", G, "Find missing daily partitions", "M",
  "Given S3 prefixes like <code>dt=2026-12-01/</code>, find which days are missing between the first and last one.",
  io=[("Input", "['dt=2026-12-01/', 'dt=2026-12-02/', 'dt=2026-12-05/', 'dt=2026-12-06/']"), ("Output", "['2026-12-03', '2026-12-04']")],
  sols=[S("optimal", "Set difference against a generated range", '''
from datetime import date, timedelta
prefixes = ["dt=2026-12-01/", "dt=2026-12-02/", "dt=2026-12-05/", "dt=2026-12-06/"]
have = {date.fromisoformat(p.split("=")[1].rstrip("/")) for p in prefixes}
lo, hi = min(have), max(have)
expected = {lo + timedelta(days=i) for i in range((hi - lo).days + 1)}
print([d.isoformat() for d in sorted(expected - have)])
''', "O(days)", "O(days)")])

P("dt-overlap", G, "Do two date ranges overlap? Merge overlapping ranges", "M",
  "Check whether two bookings overlap, then merge a list of possibly overlapping ranges.",
  io=[("Input", "[(1, 5), (4, 8), (10, 12), (11, 15)] as days"), ("Output", "[(1, 8), (10, 15)]")],
  sols=[S("optimal", "start1 <= end2 and start2 <= end1; sort then sweep", '''
from datetime import date
def overlaps(a, b):
    return a[0] <= b[1] and b[0] <= a[1]
print(overlaps((date(2026, 12, 1), date(2026, 12, 5)), (date(2026, 12, 5), date(2026, 12, 9))))
def merge(ranges):
    out = []
    for s, e in sorted(ranges):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out
print(merge([(1, 5), (4, 8), (10, 12), (11, 15)]))
''', "O(n log n)", "O(n)")])

P("dt-duration-format", G, "Format seconds as a readable duration", "E",
  "Turn a number of seconds into <code>'1d 02:03:04'</code>, and parse <code>'2h 30m'</code> back to seconds.",
  io=[("Input", "93784; '2h 30m'"), ("Output", "'1d 02:03:04'; 9000")],
  sols=[S("pythonic", "divmod chain and a regex", '''
import re
from datetime import timedelta
def fmt(sec):
    d, rem = divmod(int(sec), 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    return f"{d}d {h:02d}:{m:02d}:{s:02d}"
def parse(s):
    units = {"d": 86400, "h": 3600, "m": 60, "s": 1}
    return sum(int(n) * units[u] for n, u in re.findall(r"(\\d+)\\s*([dhms])", s))
print(fmt(93784), str(timedelta(seconds=93784)), parse("2h 30m"), parse("1d 5s"))
''', "O(1)", "O(1)")])

P("dt-epoch", G, "Epoch seconds and milliseconds", "E",
  "Convert epoch milliseconds from Kafka/Kinesis to an ISO UTC string and back; detect whether a number is seconds or milliseconds.",
  io=[("Input", "1765300000123"), ("Output", "'2025-12-09T17:06:40.123000+00:00'")],
  sols=[S("pythonic", "fromtimestamp with tz=utc", '''
from datetime import datetime, timezone
def to_dt(ts):
    if ts > 1e11:                        # bigger than year ~5138 in seconds: must be ms
        ts = ts / 1000
    return datetime.fromtimestamp(ts, tz=timezone.utc)
d = to_dt(1765300000123)
print(d.isoformat(), to_dt(1765300000).isoformat())
print(int(d.timestamp() * 1000))
''', "O(1)", "O(1)")])
