import sys
import json, os
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_compiled.ui_calendar import Ui_Calendar
from widgets.CustomCalendarStyle import CustomCalendarStyle
from controllers.CalculateSchedule import CalculateSchedule


class MyMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui_calendar = Ui_Calendar()
        self.ui_calendar.setupUi(self)
        self.cc_style = CustomCalendarStyle(self.ui_calendar)

        self.ui_calendar.radioButtonDay.clicked.connect(self.cc_style.active_radio_bth_day)
        self.ui_calendar.radioButtonNight.clicked.connect(self.cc_style.active_radio_bth_night)
        self.ui_calendar.radioButtonDayOff.clicked.connect(self.cc_style.active_radio_bth_dayoff)
        self.ui_calendar.calendarWidget.clicked.connect(self.cc_style.active_date)

        self.c_schedule = CalculateSchedule(self.ui_calendar)
        self.ui_calendar.calendarWidget.clicked.connect(self.c_schedule.set_selected_date)
        self.ui_calendar.pushButtonDone.clicked.connect(self.c_schedule.set_schedule)
        self.__init_set_objects()

        self.ui_calendar.pushButtonReset.clicked.connect(self.c_schedule.set_reset)


    def __init_set_objects(self):
        """
            При инициализации класса CalculateSchedule наполнить его свойства (color_obj, period_obj)
            данными из служебных файлов в директории ~/.mycl если они существуют

            :return: None
        """
        folder_path = os.path.expanduser("~/.mycl")
        f_color_path = os.path.join(folder_path, "color_obj.json")
        f_period_path = os.path.join(folder_path, "period_obj.json")
        if os.path.isdir(folder_path):
            if os.path.isfile(f_color_path):
                with open(f_color_path, 'r', encoding='utf-8') as f:
                    self.c_schedule.color_obj = json.load(f)
                if os.path.isfile(f_period_path):
                    with open(f_period_path, 'r', encoding='utf-8') as f:
                        self.c_schedule.period_obj = json.load(f)
                    self.ui_calendar.checkBoxCustomise.click()
                    self.ui_calendar.pushButtonDone.click()
                    self.ui_calendar.checkBoxCustomise.click()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyMainWindow()
    window.show()
    sys.exit(app.exec())
