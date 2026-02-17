# Calendar app

## Running a project in Qt Creator IDE

1. Download and Open Qt Creator IDE:
* [Download the portable version for Windows](
   https://github.com/qt-creator/qt-creator/releases/download/v18.0.2/qtcreator-windows-x64-msvc-18.0.2.7z
   "github.com/qt-creator/v18.0.2")
2. Go: **Open Project** > **[directory path]/pyproject.toml** > **Open** > **Configure project**
3. Open a terminal in the IDE and activate the virtual environment: 
- For Linux (Python 3.14.0): 
```bash
source ./.qtcreator/Python_3_14_0venv/bin/activate
```
- For Windows (Python 3.14.0): 
```powershell
.\.qtcreator\Python_3_14_venv\Scripts\activate
```
4. Install dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt 
```
5. Run Ctrl+R

## Example App
![Calendar](./res/calendar.png)
