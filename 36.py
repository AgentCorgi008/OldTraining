# здесь объявляйте классы
class DateError(Exception):
    pass


class DateString:
    def __init__(self, date_string):
        self.check_date(date_string)
        self.date_string = date_string

    def __str__(self):
        day, month, year = date_string.split(".")
        return f"{day.rjust(2, '0')}.{month.rjust(2, '0')}.{year}"

    @staticmethod
    def check_date(date_string):
        try:
            day, month, year = date_string.split(".")
            if not 1 <= int(day) <= 31 or not 1 <= int(month) <= 12 or not 1 <= int(year) <= 3000:
                raise DateError
        except (TypeError, ValueError):
            raise DateError


date_string = input()

# здесь создавайте объект класса DateString и выполняйте обработку исключений
try:
    date = DateString(date_string)
except DateError as d:
    print("Неверный формат даты")
else:
    print(date)
