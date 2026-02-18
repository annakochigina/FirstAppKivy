from kivy.app import App
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.uix.slider import Slider
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
import random


class MyButton(Button):
    def __init__(self, screen, direction='right', goal='main',  **kwargs):
        super().__init__(**kwargs)
        self.screen = screen
        self.direction = direction
        self.goal = goal

    def on_press(self):
        Window.clearcolor = (0, 0, 0, 1)
        self.screen.manager.transition.direction = self.direction
        self.screen.manager.current = self.goal

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_h_layout = BoxLayout(padding=8)

        layout_v = BoxLayout(orientation='vertical')
        layout_v.add_widget(MyButton(self, direction='right', goal='first', text='Экран 1'))
        layout_v.add_widget(MyButton(self, direction='left', goal='second',text='Экран 2'))
        layout_v.add_widget(MyButton(self, direction='up', goal='third',text='Экран 3'))
        layout_v.add_widget(MyButton(self, direction='down', goal='fourth',text='Экран 4'))

        main_h_layout.add_widget(Label(text='Выбери экран', font_size='28sp'))
        main_h_layout.add_widget(layout_v)
        self.add_widget(main_h_layout)

class FirstScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        main_layout = BoxLayout()

        button_container = BoxLayout(orientation='vertical', size_hint=(0.3, 0.5), pos_hint={'x':0.5, 'center_y':0.5}, spacing=10)
        choice_btn = MyButton(self, direction='right', goal='first', text='Выбор 1', pos_hint={'x':1})
        button_container.add_widget(choice_btn)
        button_container.add_widget(MyButton(self, text='Назад', pos_hint={'x':0}))
        button_container.add_widget(MyButton(self, direction='right', goal='second', text='Следующий экран', pos_hint={'x':1}))

        self.image_container = BoxLayout(orientation='vertical', size_hint=(0.7, 0.5), pos_hint={'x':0.5, 'center_y':0.5}, spacing=10)

        main_layout.add_widget(button_container)
        main_layout.add_widget(self.image_container)

        self.add_widget(main_layout)
        
        choice_btn.on_press = self.add_new_widget

    def add_new_widget(self):
        self.image_container.clear_widgets()
        image = Image(source='image_first_screen.jpeg', size_hint=(0.5, 0.5), pos_hint={'x':0.5})
        self.image_container.add_widget(image)

class SecondScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = BoxLayout(orientation='vertical')

        password_container = BoxLayout(size_hint=(0.6, 0.1), pos_hint={'center_x':0.5})
        self.info_label = Label(text='Выбор 2')
        password_container.add_widget(Label(text='Введите пароль:'))
        self.input_text = TextInput(hint_text='Введите пароль', multiline=False)
        password_container.add_widget(self.input_text)

        button_container = BoxLayout(size_hint=(0.75, 0.20), pos_hint={'center_x':0.5})
        button_container.add_widget(MyButton(self, direction='right', goal='main', text='Назад'))
        btn_ok = Button(text='OK!')
        button_container.add_widget(btn_ok)
        button_container.add_widget(MyButton(self, direction='right', goal='third', text='Следующий экран', pos_hint={'x': 1}))


        main_layout.add_widget(self.info_label)
        main_layout.add_widget(password_container)
        main_layout.add_widget(button_container)

        self.add_widget(main_layout)

        btn_ok.on_press = self.on_edit

    def on_edit(self):
        if self.input_text.text != '':
            self.info_label.text = f'Выбор 2 {self.input_text.text}'
            self.input_text.text = ''

    def on_enter(self):
        self.input_text.focus = True

class ThirdScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        # основная сетка виджетов
        content_layout = GridLayout(cols=2, spacing=15, size_hint_y=1)

        # 1. Секция с изображением
        image_container = BoxLayout(orientation='vertical', spacing=10)
        image_label = Label(text='Пример изображения', font_size='14sp', color=(0.1, 0.1, 0.1, 1), size_hint_y=0.2)
        image_container.add_widget(image_label)

        self.image_widget = Image(size_hint_y=1)
        image_container.add_widget(self.image_widget)

        # Кнопка для смены изображения
        image_button = Button(text='Сменить изображение', size_hint_y=0.2, background_color=(0.4, 0.6, 0.8, 1), color=(1, 1, 1, 1))
        image_button.bind(on_press=self.change_image)
        image_container.add_widget(image_button)
        content_layout.add_widget(image_container)

        # 2. Секция с текстовым вводом и кнопками
        text_container = BoxLayout(orientation='vertical', spacing=10)
        self.text_input = TextInput(hint_text='Введите текст здесь', multiline=False, size_hint_y=0.3, font_size='16sp')

        text_container.add_widget(self.text_input)
        text_button1 = Button(text='Показать текст', size_hint_y=0.2, background_color=(0.2, 0.7, 0.3, 1), color=(1, 1, 1, 1))
        text_button1.bind(on_press=self.show_text)
        text_container.add_widget(text_button1)

        # Метка для вывода информации
        self.info_label = Label(text='Текст появится здесь', size_hint_y=0.5, font_size='14sp', color=(0.2, 0.2, 0.2, 1), halign='center', valign='middle')
        text_container.add_widget(self.info_label)
        content_layout.add_widget(text_container)

        slider_label = Label(text='Регулировка размера', font_size='14sp', color=(0.1, 0.1, 0.1, 1), size_hint_y=0.1)
        text_container.add_widget(slider_label)

        # Слайдер
        self.slider = Slider(min=0, max=100, value=50, size_hint_y=0.2, cursor_size=(40, 40))
        self.slider.bind(value=self.on_slider_change)
        text_container.add_widget(self.slider)

        # Метка для отображения значения слайдера
        self.slider_value_label = Label(text='Значение: 50', font_size='16sp', color=(0.3, 0.5, 0.9, 1), size_hint_y=0.2)
        text_container.add_widget(self.slider_value_label)

        main_layout.add_widget(content_layout)

        # Нижняя панель с дополнительными кнопками
        bottom_layout = BoxLayout(size_hint_y=0.15, spacing=10)

        # Кнопка для выхода
        bottom_layout.add_widget(MyButton(self, direction='right', goal='main', text='Назад'))

        # Кнопка для изменения цвета
        color_button = Button(text='Сменить цвет фона', background_color=(0.5, 0.5, 0.5, 1), color=(1, 1, 1, 1))
        color_button.on_press = self.change_background
        bottom_layout.add_widget(color_button)

        # Кнопка для перехода на следующий экран
        bottom_layout.add_widget(MyButton(self, direction='right', goal='fourth', text='Следующий экран', pos_hint={'x': 1}))

        main_layout.add_widget(bottom_layout)
        self.add_widget(main_layout)

    def change_image(self, instance):
        list_image = ['first_mem.bmp', 'second_mem.jpg', 'third_mem.jpg']
        index_image = random.randint(0, len(list_image) - 1)
        self.image_widget.source = list_image[index_image]

    def show_text(self, instance):
        if self.text_input.text:
            self.info_label.text = f'{self.text_input.text}'
        else:
            self.show_popup('Поле ввода пустое!', 'Поле ввода пустое. Введите нужный текст!')

    def on_slider_change(self, instance, value):
        self.slider_value_label.text = f'Значение: {int(value)}'
        self.info_label.font_size = f'{12 + int(value) / 10}sp'

    def use_slider_value(self, instance):
        value = int(self.slider.value)
        self.simple_label.text = f'Выбрано значение: {value}'

    def change_background(self):
        Window.clearcolor = (random.random(), random.random(), random.random(), 1)

    def show_popup(self, title, message):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=message, font_size='16sp'))

        close_button = Button(text='Закрыть', height=50, background_color=(0.3, 0.5, 0.9, 1))
        content.add_widget(close_button)

        popup = Popup(title=title, content=content, size_hint=(0.6, 0.4), auto_dismiss=False)
        close_button.bind(on_press=popup.dismiss)
        popup.open()

class FourthScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with open('big_text.txt', encoding='utf-8') as file:
            text_file = file.read()

        main_v_layout = BoxLayout(orientation='vertical', padding=8)

        btn_back = MyButton(self, direction='left', goal='main', text="Назад", size_hint=(1, 0.2))
        info_label = Label(text='Дополнительное задание', size_hint=(1, 0.2))
        self.big_text = Label(text=text_file, size_hint_y=None, font_size='25sp', halign='left', valign='top')
        self.scroll_text = ScrollView(size_hint=(1, 1))

        self.scroll_text.add_widget(self.big_text)
        self.big_text.bind(size=self.resize_big_text)

        main_v_layout.add_widget(info_label)
        main_v_layout.add_widget(btn_back)
        main_v_layout.add_widget(self.scroll_text)
        self.add_widget(main_v_layout)

    def resize_big_text(self, *args):
        self.big_text.text_size = (self.big_text.width, None)
        self.big_text.texture_update()
        self.big_text.height = self.big_text.texture_size[1]

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(FirstScreen(name='first'))
        sm.add_widget(SecondScreen(name='second'))
        sm.add_widget(ThirdScreen(name='third'))
        sm.add_widget(FourthScreen(name='fourth'))
        return sm

app = MyApp()
app.run()