from kivy.app import App
from kivy.uix.label  import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout 

from kivy.core.window import Window



Window.size = (300, 500)
Window.clearcolor = (128/255, 0/255, 128/255, 0.5)
Window.title = "Калькулятор відсотків"

class MyApp (App):

    def __init__(self):
        super().__init__()
        self.label = Label(text = "Калькулятор відсотків", font_size=20)

        self.input_price = TextInput(hint_text = "Вкажіть початкову вартість (грн.)", multiline = False, text ="" )
        self.input_percent = TextInput(hint_text = "Вкажіть знижку  (%)", multiline = False, text ="" )
        self.input_last_price = TextInput(hint_text = "Вкажіть кінцеву вартість (грн.)", multiline = False, text = "" )

        self.btn  = Button(text = "Порахувати", font_size=20)
        self.btn.bind(on_press=self.btn_calculation)

        self.price = Label(text = "Початкова ціна ")
        self.percent = Label(text = "Відсоток знижки")
        self.last_price = Label(text = "Кінцева ціна")

        

    def btn_calculation(self, *args):
        
        in_price = self.input_price.text
        in_percent = self.input_percent.text
        in_last_price = self.input_last_price.text
        
        error = "Помилка"
        
        try:
            if in_price == "" and 100 >= int(in_percent)  :

                num_percent = float(in_percent)
                num_last_price = float(in_last_price)

                calculation = num_last_price/(1 - num_percent/100)
                result = round(calculation, 2)

                self.price.text = "Початкова ціна: " + str(result)
                self.percent.text = "Відсоток знижки: " + str(in_percent) +"%"
                self.last_price.text = "Кінцева ціна: " + str(in_last_price)

            elif in_percent == "":
                
                num_in_price = float(in_price)
                num_last_price = float(in_last_price)

                calculation = ((num_in_price - num_last_price) /num_in_price)*100
                result = round(calculation, 2)

                self.price.text = "Початкова ціна: " + str(in_price)
                self.percent.text = "Відсоток знижки: " + str(result)
                self.last_price.text = "Кінцева ціна: " + str(in_last_price)

            elif in_last_price ==  "" and  100 >= int(in_percent) :

                num_in_price = float(in_price)
                num_in_percent = float(in_percent)
                
                calculation = num_in_price - (num_in_price/100)*num_in_percent
                result = round(calculation, 2)

                self.price.text = "Початкова ціна: " + str(in_price)
                self.percent.text = "Відсоток знижки: " + str(in_percent) + "%"
                self.last_price.text = "Кінцева ціна: " + str(result)
        
        except ValueError:
        
            self.price.text = error
            self.percent.text = error
            self.last_price.text = error
        
        self.input_price.text = ""
        self.input_percent.text = ""
        self.input_last_price.text = ""

        



    def build(self):
        box = BoxLayout(orientation = "vertical")
  
        box.add_widget(self.label)

        box.add_widget(self.input_price)
        box.add_widget(self.input_percent)
        box.add_widget(self.input_last_price)

        box.add_widget(self.btn)

        box.add_widget(self.price)
        box.add_widget(self.percent)
        box.add_widget(self.last_price)

        return box
    


if __name__== "__main__":
    MyApp().run()