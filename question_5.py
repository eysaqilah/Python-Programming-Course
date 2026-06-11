# COMP9021 25T2 - Rachid Hamadi
# Sample Exam Question 5


'''
Write a function that accepts a year between 1913 and 2013 inclusive
and displays the maximum inflation during that year and the month(s)
in which it was achieved.
You might find the reader() function of the csv module useful,
but you can also use the split() method of the str class.
Make use of the attached cpiai.csv file.
'''

import csv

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
    # months = 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
    with open('cpiai.csv') as f:
        x = csv.reader(f)
        data = list(x)
        def get_max_inflation(year,data):
            inflation_list=[]
            for line in data:
                date = line[0]
                inflation = line[2]
                if str(year) in date:
                    inflation_list.append(inflation)
            return max(inflation_list)
        
        get_max = get_max_inflation(year,data)
        
        month = {"01":"Jan","02":"Feb","03": "Mar","04": 'Jun', "05":"May","06":"Jun","07":"Jul","08":"Aug","09":"Sep","10":"Oct","11":"Nov","12":"Dec"}
        get_month = []
        for line in data:
            date = line[0]
            _= line[1]
            inflation = line[2]
            if str(year) in date:
                _, m, _ = date.split('-')
                if get_max == inflation:
                    get_month.append(month[m])
        if len(get_month) > 1:
            m_str = ", ".join(get_month)
        else:
            m_str = "".join(get_month)
        print(f"In {year}, maximum inflation was: {get_max}")
        print(f"It was achieved in the following months: {m_str}")


if __name__ == '__main__':
    import doctest
    doctest.testmod()
