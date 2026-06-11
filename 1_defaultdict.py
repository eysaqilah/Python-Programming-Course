'''
Will be tested with year between 1913 and 2013.
You might find the reader() function of the csv module useful,
but you can also use the split() method of the str class.
'''
import csv
from collections import defaultdict

def f(year):
    '''
    >>> f(1914)
    In 1914, maximum inflation was: 2.0
    It was achieved in the following months: Aug
    >>> f(1922)
    In 1922, maximum inflation was: 0.6
    It was achieved in the following months: Jul, Oct, Nov, Dec
    >>> f(1995)
    In 1995, maximum inflation was: 0.4
    It was achieved in the following months: Jan, Feb
    >>> f(2013)
    In 2013, maximum inflation was: 0.82
    It was achieved in the following months: Feb
    '''

    with open("cpiai.csv") as f:
        x = csv.reader(f)
        data = list(x)
        month = {"01":"Jan","02":"Feb","03": "Mar","04": 'Jun', "05":"May","06":"Jun","07":"Jul","08":"Aug","09":"Sep","10":"Oct","11":"Nov","12":"Dec"}
        inflation_months = defaultdict(list)

        for line in data:
            date = line[0]
            inflation = line[2]

            if str(year) in date:
                _, m, _ = date.split("-")
                inflation_months[inflation].append(month[m])
        # print(inflation_months)

        get_max = max(inflation_months)
        # print(get_max)
        get_month = inflation_months[get_max]

        print(get_month)
        m_str = ", ".join(get_month)
        print(f"In {year}, maximum inflation was: {get_max}")
        print(f"It was achieved in the following months: {m_str}")

f(1922)
f(1914)