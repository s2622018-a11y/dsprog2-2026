from dataclasses import field
import math
import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class SciButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_800
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalcApp(ft.Container):
    def init(self):
        self.reset()
        self.width = 560
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", size=28, color=ft.Colors.WHITE)

       
        sci_panel = ft.Column(
            expand=2,
            controls=[
                ft.Row(
                    controls=[
                        SciButton(key="sin", content="sin", on_click=self.button_clicked),
                        SciButton(key="cos", content="cos", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(key="tan", content="tan", on_click=self.button_clicked),
                        SciButton(key="√", content="√", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(key="log", content="log", on_click=self.button_clicked),
                        SciButton(key="ln", content="ln", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(key="e", content="e", on_click=self.button_clicked),
                        SciButton(key="π", content="π", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        SciButton(key="Γ", content="Γ", on_click=self.button_clicked),
                        SciButton(key="erf", content="erf", on_click=self.button_clicked),
                    ]
                ),
            ],
        )

        
        normal_panel = ft.Column(
            expand=4,
            controls=[
                ft.Row(
                    controls=[
                        ExtraActionButton(key="AC", content="AC", on_click=self.button_clicked),
                        ExtraActionButton(key="+/-", content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(key="%", content="%", on_click=self.button_clicked),
                        ActionButton(key="/", content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(key="7", content="7", on_click=self.button_clicked),
                        DigitButton(key="8", content="8", on_click=self.button_clicked),
                        DigitButton(key="9", content="9", on_click=self.button_clicked),
                        ActionButton(key="*", content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(key="4", content="4", on_click=self.button_clicked),
                        DigitButton(key="5", content="5", on_click=self.button_clicked),
                        DigitButton(key="6", content="6", on_click=self.button_clicked),
                        ActionButton(key="-", content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(key="1", content="1", on_click=self.button_clicked),
                        DigitButton(key="2", content="2", on_click=self.button_clicked),
                        DigitButton(key="3", content="3", on_click=self.button_clicked),
                        ActionButton(key="+", content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(key="0", content="0", expand=2, on_click=self.button_clicked),
                        DigitButton(key=".", content=".", on_click=self.button_clicked),
                        ActionButton(key="=", content="=", on_click=self.button_clicked),
                    ]
                ),
            ],
        )

        self.content = ft.Column(
            controls=[
                ft.Row(controls=[self.result], alignment=ft.MainAxisAlignment.END),
                ft.Row(
                    controls=[sci_panel, normal_panel],
                    vertical_alignment=ft.CrossAxisAlignment.START,
                ),
            ]
        )

    def button_clicked(self, e):
        data = e.control.content
        print(f"Button clicked with data = {data}")
        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()

        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = data
                self.new_operand = False
            else:
                self.result.value = self.result.value + data

        elif data in ("e", "π"):
            const_val = math.e if data == "e" else math.pi
            self.result.value = str(self.format_number(round(const_val, 12)))
            self.new_operand = True

        elif data in ("sin", "cos", "tan", "log", "ln", "√", "Γ", "erf"):
            self.result.value = self.calculate_scientific(data, self.result.value)
            self.new_operand = True

        elif data in ("+", "-", "*", "/"):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.operator = data
            if self.result.value == "Error":
                self.operand1 = "0"
            else:
                self.operand1 = float(self.result.value)
            self.new_operand = True

        elif data in ("="):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.reset()

        elif data in ("%"):
            self.result.value = float(self.result.value) / 100
            self.reset()

        elif data in ("+/-"):
            if float(self.result.value) > 0:
                self.result.value = "-" + str(self.result.value)
            elif float(self.result.value) < 0:
                self.result.value = str(
                    self.format_number(abs(float(self.result.value)))
                )

        self.update()

    def calculate_scientific(self, func_name: str, value_text: str):
        try:
            x = float(value_text)
            if func_name == "sin":
                res = math.sin(math.radians(x))
            elif func_name == "cos":
                res = math.cos(math.radians(x))
            elif func_name == "tan":
                if x % 180 == 90:
                    return "Error"
                res = math.tan(math.radians(x))
            elif func_name == "log":
                if x <= 0:
                    return "Error"
                res = math.log10(x)
            elif func_name == "ln":
                if x <= 0:
                    return "Error"
                res = math.log(x)
            elif func_name == "√":
                if x < 0:
                    return "Error"
                res = math.sqrt(x)
            elif func_name == "Γ":
                res = math.gamma(x)
            elif func_name == "erf":
                res = math.erf(x)
            else:
                return "Error"

            if math.isnan(res) or math.isinf(res):
                return "Error"

            return str(self.format_number(round(res, 12)))
        except (ValueError, OverflowError):
            return "Error"

    def format_number(self, num):
        if num % 1 == 0:
            return str(int(num))
        else:
            return num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)
        elif operator == "-":
            return self.format_number(operand1 - operand2)
        elif operator == "*":
            return self.format_number(operand1 * operand2)
        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)

    def reset(self):
        self.operand1 = 0
        self.operator = "+"
        self.new_operand = True


def main(page: ft.Page):
    page.title = "科学計算つき電卓"
    calc = CalcApp()
    page.add(calc)


if __name__ == "__main__":
    ft.run(main)