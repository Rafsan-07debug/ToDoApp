import sys, os
from kivy.lang import Builder
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.uix.label import Label

# Set window size
Window.size = (500, 600)

# Load .kv file safely for both dev and PyInstaller exe
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # When running from the exe
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))  # Normal dev mode
    return os.path.join(base_path, relative_path)

# Load the KV layout
Builder.load_file(resource_path('todo.kv'))

class Todo(Widget):
    def add_task(self):
        task_text = self.ids.text.text
        num = len(self.ids.task_list.children) + 1

        if task_text.strip() != '':
            new_label = Label(
                text =  f'{num}. {task_text}',
                size_hint_y = None,
                height = 60,
                halign = 'left',
                font_size = 20,
                text_size = (self.width - 20, None)
            )

            self.ids.task_list.add_widget(new_label)
            self.ids.text.text = ''
            self.ids.totaltask.text = f'Total Task: {num}'
        
    def clear(self):
        self.ids.task_list.clear_widgets()
        self.ids.totaltask.text = 'Total Task: 0'

class default(App):
    def build(self):
        return Todo()

default().run()