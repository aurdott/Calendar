# Класс CustomCalendarStyle.

## Конструктор класса.

<table style="border-collapse: collapse; border: 1px solid black;">
  <tr>
    <th colspan="4">Свойства текущего состояния переключателей.</th>
  </tr>
  <tr>
    <th>Свойство</th>
    <th>Определение</th>
    <th>Тип</th>
    <th>По умолчанию</th>
  </tr>
  <tr>
    <td>radio_bth_day</td>
    <td>Состояние кнопки день</td>
    <td rowspan="3">Bool</td>
    <td>False</td>
  </tr>
  <tr>
    <td>radio_bth_night</td>
    <td>Состояние кнопки ночь</td>
    <td>False</td>
  </tr>
  <tr>
    <td>radio_bth_dayoff</td>
    <td>Состояние кнопки выходной</td>
    <td>False</td>
  </tr>
</table>
<br/>
<table style="border-collapse: collapse; border: 1px solid black;">
  <tr>
      <th colspan="4">Свойства статических цветов дат, соответствующих 
                      рабочему графику пользователя.
      </th>
  </tr>
  <tr>
    <th>Свойство</th>
    <th>Определение</th>
    <th>Тип</th>
    <th>По умолчанию</th>
  </tr>
  <tr>
    <td>__bg_color_day</td>
    <td>Свойство Background дневной смены</td>
    <td rowspan="6">Str</td>
    <td>#ffff00</td>
  </tr>
  <tr>
    <td >__color_day</td>
    <td>Свойство color дневной смены</td>
    <td>#800080</td>
  </tr>
  <tr>
    <td >__bg_color_night</td>
    <td>Свойство Background ночной смены</td>
    <td>#00008b</td>
  </tr>
  <tr>
    <td >__color_night</td>
    <td>Свойство color ночной смены</td>
    <td>#FFFFFF</td>
  </tr>
  <tr>
    <td >__bg_color_dayoff</td>
    <td>Свойство Background выходного дня</td>
    <td>#f2f5f7</td>
  </tr>
  <tr>
    <td >__color_dayoff</td>
    <td>Свойство color выходного дня</td>
    <td>#800080</td>
  </tr>
</table>
<br/>
<table style="border-collapse: collapse; border: 1px solid black;">
  <tr>
    <th colspan="4">Динамические свойства меняющие свое значение цвета в 
                    процессе исполнения программы.
    </th>
  </tr>
  <tr>
    <th>Свойство</th>
    <th>Определение</th>
    <th>Тип</th>
    <th>По умолчанию</th>
  </tr>
  <tr>
    <td>background_color</td>
    <td>Свойство даты Background</td>
    <td rowspan="4">Str</td>
    <td>white</td>
  </tr>
  <tr>
    <td>color</td>
    <td>Свойство даты color</td>
    <td>red</td>
  </tr>
  <tr>
    <td>background_color_hover</td>
    <td>Свойство даты Background при наведении</td>
    <td>white</td>
  </tr>
  <tr>
    <td>color_hover</td>
    <td>Свойство даты color при наведении</td>
    <td>red</td>
  </tr>
</table>

## Методы класса

<table style="border-collapse: collapse; border: 1px solid black;">
  <tr>
    <th>Метод</th>
    <th>Определение</th>
    <th>Возвращает</th>
  </tr>
  <tr>
    <td>_set_selected_date_color</td>
    <td>Обновляет background-color выбранной даты виджета календаря 
        (QCalendarWidget) (любой даты)
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>_set_hover_date_color</td>
    <td>Обновляет css свойства при наведении на дату виджета календаря 
        (QCalendarWidget) (на любую дату)
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>_set_date_color</td>
    <td>Обновляет background-color выбранной даты виджета календаря (QCalendarWidget) навсегда
        (только для этой даты)
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>set_date_color</td>
    <td>Публичный метод. Обновляет background-color, color даты виджета 
        календаря (QCalendarWidget) в соответствии с полученным аргументом 
        current_date.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>active_radio_bth_day</td>
    <td>Публичный метод. Обновляет свойства текущего состояния 
    переключателей. Активирует переключатель - дневная смена. Вызывает 
    метод для обновления background-color выбранной даты полбзователем.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>active_radio_bth_night</td>
    <td>Публичный метод. Обновляет свойства текущего состояния 
        переключателей. Активирует переключатель - ночная смена. Вызывает 
        метод для обновления background-color выбранной даты полбзователем.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>active_radio_bth_dayoff</td>
    <td>Публичный метод. Обновляет свойства текущего состояния 
        переключателей. Активирует переключатель - выходной. Вызывает метод 
        для обновления background-color выбранной даты полбзователем.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>active_date</td>
    <td>Публичный метод. На основе свойств текущего состояния переключателей 
        присваивает динамическим свойствам статические цвета соответствующие 
        рабочей смене или выходному дню.Вызывает метод для обновления 
        background-color выбранной даты пользователем.
    </td>
    <td>None</td>
  </tr>
  <tr>
    <td>set_default_style</td>
    <td>Публичный метод.Сбрасывает применённые стили к calendarWidget до 
        начального состояния.
    </td>
    <td>None</td>
  </tr>
</table>

