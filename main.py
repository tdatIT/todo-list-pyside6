import json
from datetime import datetime

from PySide6.QtWidgets import QAbstractItemView, QApplication, QInputDialog, QInputDialog, QListWidgetItem, QMainWindow, QMessageBox, QTableWidgetItem

from todo_list import Ui_MainWindow

PENDING_STATUS = "pending"
COMPLETED_STATUS = "completed"


class ToDoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.tasks = []

        self.ui.btnAdd.clicked.connect(self.add_task)
        self.ui.btnDone.clicked.connect(self.mark_task_done)
        self.ui.tblTask.itemDoubleClicked.connect(self.edit_task)
        self.ui.btnEdit.clicked.connect(self.edit_task)
        self.ui.btnDelete.clicked.connect(self.delete_task)
        self.ui.btnExport.clicked.connect(self.export_tasks)
        self.ui.btnSearch.clicked.connect(self.search_tasks)
        self.init_windows()

    def add_task(self):
        taskText = self.ui.txtTask.text().strip()
        if not taskText:
            QMessageBox.warning(self, "Input Error", "Please enter a task.")
            return
        else:
            self.tasks.append({
                "name": taskText,
                "status": PENDING_STATUS
            })
            self.ui.txtTask.clear()
            self.display_tasks()

    def init_windows(self):
        self.ui.tblTask.setRowCount(0)
        self.ui.tblTask.setColumnCount(2)
        self.ui.tblTask.setHorizontalHeaderLabels(["Task", "Status"])
        self.ui.tblTask.setColumnWidth(0, 200)
        self.ui.tblTask.setColumnWidth(1, 100)
        self.ui.tblTask.setEditTriggers(QAbstractItemView.NoEditTriggers)

    def display_tasks(self):
        self.ui.tblTask.setRowCount(0)
        for task in self.tasks:
            row_position = self.ui.tblTask.rowCount()
            self.ui.tblTask.insertRow(row_position)
            self.ui.tblTask.setItem(row_position, 0, QTableWidgetItem(task["name"]))
            self.ui.tblTask.setItem(row_position, 1, QTableWidgetItem(task["status"]))
    
    def mark_task_done(self):
        selected_items = self.ui.tblTask.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "Please select a task to mark as done.")
            return
        else:
            selected_row = self.ui.tblTask.currentRow()
            self.tasks[selected_row]["status"] = COMPLETED_STATUS
            self.display_tasks()
    
    def edit_task(self, item):
        row = item.row()
        task_name = self.tasks[row]["name"]
        new_task_name, ok = QInputDialog.getText(self, "Edit Task", "Task Name:", text=task_name)
        if ok and new_task_name.strip():
            self.tasks[row]["name"] = new_task_name.strip()
            self.display_tasks()

    def delete_task(self):
        selected_items = self.ui.tblTask.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "Please select a task to delete.")
            return
        else:
            selected_row = self.ui.tblTask.currentRow()
            del self.tasks[selected_row]
            self.display_tasks()

    def export_tasks(self):
        # Export json file with all tasks and timestamps for filename with UTF-8 encoding
        file_name = f"tasks_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(self.tasks, file, ensure_ascii=False, indent=4)


    def search_tasks(self):
        search_text = self.ui.txtTask.text().strip().lower()
        if not search_text:
            self.display_tasks()
            return
        filtered_tasks = [task for task in self.tasks if search_text in task["name"].lower()]
        self.ui.tblTask.setRowCount(0)
        for task in filtered_tasks:
            row_position = self.ui.tblTask.rowCount()
            self.ui.tblTask.insertRow(row_position)
            self.ui.tblTask.setItem(row_position, 0, QTableWidgetItem(task["name"]))
            self.ui.tblTask.setItem(row_position, 1, QTableWidgetItem(task["status"]))
                

app = QApplication([])
window = ToDoApp()
window.show()
app.exec()
