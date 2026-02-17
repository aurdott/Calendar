from PySide6.QtCore import QDate
from PySide6.QtGui import QTextCharFormat, QColor, QBrush, QPalette


class CustomCalendarStyle:
    def __init__(self, ui_calendar):
        super().__init__()
        self.ui_calendar = ui_calendar
        self.format = QTextCharFormat()

        # Текущее состояние переключателей. (динамически задаваемые свойства)
        # соответствуют radioButton{Day,Night,DayOff}
        self.radio_bth_day = False
        self.radio_bth_night = False
        self.radio_bth_dayoff = False

        # Статические цвета дат, соответствующие рабочему графику пользователя
        # соответствуют radioButton{Day,Night,DayOff}
        self.__bg_color_day = '#ffff00'
        self.__color_day = '#800080'
        self.__bg_color_night = '#00008b'
        self.__color_night = '#FFFFFF'
        self.__bg_color_dayoff = '#f2f5f7'
        self.__color_dayoff = '#800080'

        # Динамические свойства меняющие свое значение цвета в процессе исполнения программы.
        # соответствуют radioButton{Day,Night,DayOff}
        self.background_color = ''
        self.color = ''
        self.background_color_hover = ''
        self.color_hover = ''


    def _set_selected_date_color(self):
        """
            Обновляет background-color выбранной даты виджета календаря (QCalendarWidget) (любой даты)

            :return: None
        """
        self.ui_calendar.calendarWidget.setStyleSheet(f"""
            QCalendarWidget QAbstractItemView::item:selected {{
                background-color: {self.background_color};
            }}
            """)


    def _set_hover_date_color(self):
        """
            Обновляет css свойства при наведении на дату виджета календаря (QCalendarWidget)
            (на любую дату)

            :return: None
        """
        self.ui_calendar.calendarWidget.setStyleSheet(f"""
            QCalendarWidget QAbstractItemView::item:hover {{
                background-color: {self.background_color_hover};
                color: {self.color_hover};
                border-radius: 4px;
            }}
            """)


    def _set_date_color(self):
        """
            Обновляет background-color выбранной даты виджета календаря (QCalendarWidget) навсегда
            (только для этой даты)

            :return: None
        """
        date = self.ui_calendar.calendarWidget.selectedDate()
        year = date.year()
        month = date.month()
        day = date.day()
        self.format.setBackground(QBrush(QColor(f"{self.background_color}"))) # Цвет фона
        self.format.setForeground(QBrush(QColor(f"{self.color}")))    # Цвет текста
        self.ui_calendar.calendarWidget.setDateTextFormat(QDate(year, month, day), self.format)


    def set_date_color(self, current_date=[[1981, 7, 29], 'day']):
        """
            Публичный метод.
            Обновляет background-color, color даты виджета календаря (QCalendarWidget)
            в соответствии с полученным аргументом current_date.

            :param list current_date: [[1981, 7, 29], 'day|night|dayoff']
            :return: None
        """
        year = current_date[0][0]
        month = current_date[0][1]
        day = current_date[0][2]
        what_day = current_date[1]
        match what_day:
            case 'day':
                self.background_color = self.__bg_color_day
                self.color = self.__color_day
            case 'night':
                self.background_color = self.__bg_color_night
                self.color = self.__color_night
            case 'dayoff':
                self.background_color = self.__bg_color_dayoff
                self.color = self.__color_dayoff
        self.format.setBackground(QBrush(QColor(f"{self.background_color}"))) # Цвет фона
        self.format.setForeground(QBrush(QColor(f"{self.color}")))    # Цвет текста
        self.ui_calendar.calendarWidget.setDateTextFormat(QDate(year, month, day), self.format)


    def active_radio_bth_day(self):
        """
           Публичный метод.
           Обновляет свойства текущего состояния переключателей.
           Активирует переключатель - дневная смена.
           Вызывает метод для обновления background-color выбранной даты полбзователем.

           :return: None
       """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            self.radio_bth_day = True
            self.radio_bth_night = False
            self.radio_bth_dayoff = False
            #self.background_color_hover = self.__bg_color_day
            #self.color_hover = self.__color_day
            self._set_hover_date_color()
            self._set_selected_date_color()
        else:
            self.ui_calendar.radioButtonDay.setChecked(False)


    def active_radio_bth_night(self):
        """
           Публичный метод.
           Обновляет свойства текущего состояния переключателей.
           Активирует переключатель - ночная смена.
           Вызывает метод для обновления background-color выбранной даты полбзователем.

           :return: None
        """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            self.radio_bth_day = False
            self.radio_bth_night = True
            self.radio_bth_dayoff = False
            #self.background_color_hover = self.__bg_color_night
            #self.color_hover = self.__color_night
            self._set_hover_date_color()
            self._set_selected_date_color()
        else:
            self.ui_calendar.radioButtonNight.setChecked(False)


    def active_radio_bth_dayoff(self):
        """
           Публичный метод.
           Обновляет свойства текущего состояния переключателей.
           Активирует переключатель - выходной.
           Вызывает метод для обновления background-color выбранной даты полбзователем.

           :return: None
        """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            self.radio_bth_day = False
            self.radio_bth_night = False
            self.radio_bth_dayoff = True
            #self.background_color_hover = self.__bg_color_dayoff
            #self.color_hover = self.__color_dayoff
            self._set_hover_date_color()
            self._set_selected_date_color()
        else:
            self.ui_calendar.radioButtonDayOff.setChecked(False)
            #self.ui_calendar.radioButtonDayOff.setEnabled(False)
            #self.ui_calendar.radioButtonDayOff.setAutoExclusive(False)


    def active_date(self):
        """
           Публичный метод.
           На основе свойств текущего состояния переключателей присваивает динамическим свойствам
           статические цвета соответствующие рабочей смене или выходному дню.
           Вызывает метод для обновления background-color выбранной даты пользователем.

           :return: None
        """
        is_customise = self.ui_calendar.checkBoxCustomise.isChecked()
        if is_customise:
            if self.radio_bth_day:
                self.background_color = self.__bg_color_day
                self.color = self.__color_day
            if self.radio_bth_night:
                self.background_color = self.__bg_color_night
                self.color = self.__color_night
            if self.radio_bth_dayoff:
                self.background_color = self.__bg_color_dayoff
                self.color = self.__color_dayoff
            self._set_date_color()
            self._set_selected_date_color()
        else:
            self.ui_calendar.calendarWidget.setStyleSheet("")


    def set_default_style(self):
        """
           Публичный метод.
           Сбрасывает применённые стили к calendarWidget до начального состояния.

           :return: None
        """
        self.ui_calendar.calendarWidget.setDateTextFormat(None, self.format)
        self.ui_calendar.calendarWidget.setStyleSheet("")









