# Класс CalculateSchedule.

## Конструктор класса.

<table style="border-collapse: collapse; border: 1px solid black;">
  <tr>
    <th>Объект</th>
    <th>Ключ</th>
    <th>Определение</th>
    <th>Значение</th>
    <th>Определение</th>
  </tr>
  <tr>
    <td rowspan="3">color_obj</td>
    <td>days</td>
    <td>даты дневных смен</td>
    <td rowspan="4">List</td>
    <td rowspan="4">каждый элемент списка это дата в виде строки в 
        формате год,месяц,день 'yyyy,MM,dd'. Например : ['2026,03,15', 
        '2026,03,16']
    </td>
  </tr>
  <tr>
    <td>nights</td>
    <td>даты ночных смен</td>
  </tr>
  <tr>
    <td>daysoff</td>
    <td>даты выходных дней</td>
  </tr>
  <tr>
    <td>period_obj</td>
    <td>year</td>
    <td>все даты на один год</td>
  </tr>
</table>
<br/>

## Методы класса

<table style="border-collapse: collapse; border: 1px solid black;">
  <tr>
    <th>Метод</th>
    <th>Определение</th>
    <th>Возвращает</th>
  </tr>
  <tr>
    <td>__set_color_obj__date_color</td>
    <td>Принимает входящие параметры str. Цвет в формате HEX и дату в формате 
        'yyyy,MM,dd'. Добавляет в объект color_obj выбранную пользователем 
        дату в соответствии с её цветом
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>__selected_date_color</td>
    <td>получает из calendarWidget цвет выбранной пользователем даты</td>
    <td>(str) цвет (HEX) выбранной пользователем даты </td>
  </tr>
  <tr>
    <td>__selected_date</td>
    <td>получает из calendarWidget выбранную пользователем дату.</td>
    <td>(str) выбранная пользователем дата в формате "yyyy,MM,dd"</td>
  </tr>
  <tr>
    <td>_find_min_date</td>
    <td>Получает наименьшую дату из объекта color_obj</td>
    <td>(str) наименьшая дата из объекта color_obj в формате "yyyy,MM,dd"</td>
  </tr>
  <tr>
    <td>_calc_end_date</td>
    <td>Принимает входящий параметр - начальная дата в формате "yyyy,MM,dd". 
        Вычисляет конечную дату + 1год от начальной даты.
    </td>
    <td>конечная дата (+ 1год от начальной)</td>
  </tr>
  <tr>
    <td>set_selected_date</td>
    <td>Публичный метод. 
        Методами класса получает выделенную пользователем дату и её цвет.
        Методом класса добавляет в объект color_obj выбранную пользователем 
        дату в соответствии с её цветом.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>_calc_period_dates</td>
    <td>Заполняет объект period_obj датами от начальной до конечной. 
        Использует методы класса для определения начальной и конечной даты.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>_save_obj_in_file</td>
    <td>Сохраняет объекты класса в файлы color_obj.json, period_obj.json в 
        директории ~/.mycl
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>set_schedule</td>
    <td>Публичный метод. На основе объектов класса создаёт локальный объект 
        с графиком на весь год в формате 
        [[(YYYY, MM, dd), 'day|night|dayoff'], ...]. Вызывает публичный 
        метод класса CustomCalendarStyle для отрисовки графика пользователю.
        Сохраняет объекты класса в служебные файлы методом _save_obj_in_file.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>set_reset</td>
    <td>Публичный метод. Реагирует на событие pushButtonReset. Очищает объекты 
        класса. Вызывает метод set_schedule для отрисовки графика. Вызывает 
        метод set_default_style для сброоса стилей до начального состояния.
    </td>
    <td>None</td>
  </tr>
</table>
