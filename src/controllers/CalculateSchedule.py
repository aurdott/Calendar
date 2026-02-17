from datetime import date, timedelta, datetime
import itertools
import operator
import json, os
from widgets.CustomCalendarStyle import CustomCalendarStyle


class CalculateSchedule:
    def __init__(self, ui_calendar):
        super().__init__()
        self.ui_calendar = ui_calendar
        self.color_obj = {
            'days': [],
            'nights': [],
            'daysoff': []
        }
        self.period_obj = {'year':[]}
        self.cc_style = CustomCalendarStyle(self.ui_calendar)



    def __set_color_obj__date_color(self, bg_color='', input_date=''):
        """
            Добавляем в объект color_obj выбранную пользователем дату в соответствии с её цветом.

            :param str bg_color:   цвет в формате HEX,
            :param str input_date: дата в формате 'yyyy,MM,dd'
            :return: None
        """
        match bg_color:
            case '#ffff00':
                # days
                if input_date in self.color_obj['nights']: self.color_obj['nights'].remove(input_date)
                if input_date in self.color_obj['daysoff']: self.color_obj['daysoff'].remove(input_date)
                if not input_date in self.color_obj['days']: self.color_obj['days'].append(input_date)
                self.color_obj['days'].sort()
            case '#00008b':
                # nights
                if input_date in self.color_obj['days']: self.color_obj['days'].remove(input_date)
                if input_date in self.color_obj['daysoff']: self.color_obj['daysoff'].remove(input_date)
                if not input_date in self.color_obj['nights']: self.color_obj['nights'].append(input_date)
                self.color_obj['nights'].sort()
            case '#f2f5f7':
                # dayoffs
                if input_date in self.color_obj['days']: self.color_obj['days'].remove(input_date)
                if input_date in self.color_obj['nights']: self.color_obj['nights'].remove(input_date)
                if not input_date in self.color_obj['daysoff']: self.color_obj['daysoff'].append(input_date)
                self.color_obj['daysoff'].sort()


    def __selected_date_color(self):
        """
            Получает из calendarWidget цвет выбранной пользователем даты.

            :return str: цвет выбранной пользователем даты
        """
        s_date = self.ui_calendar.calendarWidget.selectedDate()
        # Получаем формат текста для выбранной даты
        char_format = self.ui_calendar.calendarWidget.dateTextFormat(s_date)
        # Получаем цвет фона
        bg_color = char_format.background().color()
        return bg_color.name()


    def __selected_date(self):
        """
            Получает из calendarWidget выбранную пользователем дату.

            :return str: выбранная пользователем дата в формате "yyyy,MM,dd"
        """
        #y = self.ui_calendar.calendarWidget.selectedDate().year()
        #m = self.ui_calendar.calendarWidget.selectedDate().month()
        #d = self.ui_calendar.calendarWidget.selectedDate().day()
        d = self.ui_calendar.calendarWidget.selectedDate().toString("yyyy,MM,dd")
        return d


    def _find_min_date(self):
        """
            Получает наименьшую дату из объекта color_obj

            :return str: наименьшая дата из объекта color_obj в формате "yyyy,MM,dd"
        """
        all_dates = self.color_obj['days'] + self.color_obj['nights'] + self.color_obj['daysoff']
        if len(all_dates) != 0:
            min_date = min(datetime.strptime(d, '%Y,%m,%d') for d in all_dates)
            return min_date.strftime('%Y,%m,%d')


    def _calc_end_date(sefl, date_str='1981,29,07'):
        """
            Вычисляет конечную дату + 1год от начальной даты date_str

            :param str date_str: начальная дата в формате "yyyy,MM,dd"
            :return str: конечная дата (+ 1год от начальной)
        """
        date_obj = datetime.strptime(date_str, '%Y,%m,%d')
        new_year = date_obj.year + 1
        try:
            new_date = date_obj.replace(year=new_year)
            return new_date.strftime('%Y,%m,%d')
        except ValueError:
            # Обработка 29 февраля, если следующий год не високосный
            new_date = date_obj.replace(year=new_year, day=28)
            return new_date.strftime('%Y,%m,%d')



    def set_selected_date(self):
        """
           Публичный метод.
           Методами класса получает выделенную пользователем дату и её цвет.
           Методом класса добавляет в объект color_obj выбранную пользователем дату
           в соответствии с её цветом.

           :return: None
        """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            c = self.__selected_date_color()
            d = self.__selected_date()
            self.__set_color_obj__date_color(bg_color=c, input_date=d)


    def _calc_period_dates(self):
        """
            Заполняет объект period_obj датами от начальной до конечной.
            Использует методы класса для определения начальной и конечной даты.

            :return: None
        """
        min_date = self._find_min_date()
        if min_date == None:
            return
        else:
            min_y = int(min_date.split(',')[0])
            min_m = int(min_date.split(',')[1])
            min_d = int(min_date.split(',')[2])
            end_date = self._calc_end_date(date_str=min_date)
            end_y = int(end_date.split(',')[0])
            end_m = int(end_date.split(',')[1])
            end_d = int(end_date.split(',')[2])
            start_date = date(min_y, min_m, min_d)
            end_date = date(end_y, end_m, end_d)
            delta = timedelta(days=1)
            self.period_obj['year'] = []
            while start_date <= end_date:
                self.period_obj['year'].append(start_date.strftime('%Y,%m,%d'))
                start_date += delta


    def _save_obj_in_file(self):
        """
            Сохраняет объекты класса в файлы color_obj.json, period_obj.json в директории ~/.mycl

            :return: None
        """
        folder_path = os.path.expanduser("~/.mycl")
        f_color_path = os.path.join(folder_path, "color_obj.json")
        f_period_path = os.path.join(folder_path, "period_obj.json")
        os.makedirs(folder_path, exist_ok=True)

        with open(f_color_path, 'w', encoding='utf-8') as f:
            json.dump(self.color_obj, f, ensure_ascii=False, indent=4)
        with open(f_period_path, 'w', encoding='utf-8') as f:
            json.dump(self.period_obj, f, ensure_ascii=False, indent=4)


    def set_schedule(self):
        """
            Публичный метод.
            На основе объектов класса создаёт локальный объект с графиком на весь год в формате
            [[(YYYY, MM, dd), 'day|night|dayoff'], ...]. Вызывает публичный метод класса
            CustomCalendarStyle для отрисовки графика пользователю.
            Сохраняет объекты класса в служебные файлы методом _save_obj_in_file.

            :return: None
        """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            self._calc_period_dates()
            choosen_dates = []

            day = [(*list(map(int, d.split(','))), 'day') for d in self.color_obj['days']]
            night = [(*list(map(int, n.split(','))), 'night') for n in self.color_obj['nights']]
            dayoff = [(*list(map(int, df.split(','))), 'dayoff') for df in self.color_obj['daysoff']]

            choosen_dates = list(itertools.chain(day, night, dayoff))
            choosen_dates = sorted(choosen_dates, key=operator.itemgetter(0,1,2))

            dates = choosen_dates
            year = self.period_obj['year']
            dates_day = [d[-1] for d in dates]
            year_withflag = []

            if self.color_obj['days'] or self.color_obj['nights'] or self.color_obj['daysoff']:
                for i in range(0, len(year), len(dates)):
                    if (p:=(i + len(dates))) <= (q:=len(year)):
                        for y in range(len(year[i:i+len(dates)])):
                            year_withflag.append([list(map(int, year[i:i+len(dates)][y].split(','))), dates_day[y]])
                    else:
                        for y in range(len(year[i:i+(len(dates)-abs(p-q))])):
                            year_withflag.append([list(map(int, year[i:i+(len(dates)-abs(p-q))][y].split(','))), dates_day[y]])
                for i in year_withflag:
                    self.cc_style.set_date_color(current_date=i)
        self._save_obj_in_file()


    def set_reset(self):
        """
            Публичный метод.
            Реагирует на событие pushButtonReset. Очищает объекты класса.
            Вызывает метод set_schedule для отрисовки графика.
            Вызывает метод set_default_style для сброоса стилей до начального состояния.

            :return: None
        """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            del self.color_obj['days'][:]
            del self.color_obj['nights'][:]
            del self.color_obj['daysoff'][:]
            del self.period_obj['year'][:]
            self.set_schedule()
            self.cc_style.set_default_style()
