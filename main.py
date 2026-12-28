import os
import random

from kivy.app import App
from kivy.metrics import dp
from kivy.core.text import LabelBase
from kivy.core.window import Window
from kivy.resources import resource_add_path
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


# 中文字体随 APK 一起打包，避免 Android 上中文显示成方框。
APP_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(APP_DIR, "NotoSansSC-Regular.otf")
FONT_NAME = "NotoSansSC"
resource_add_path(APP_DIR)
LabelBase.register(name=FONT_NAME, fn_regular=FONT_PATH)


COLORS = {
    "三星": (0.72, 0.75, 0.80, 1),
    "四星": (0.25, 0.78, 0.95, 1),
    "五星": (1.00, 0.78, 0.20, 1),
    "大白龙": (0.78, 0.55, 1.00, 1),
    "草履虫": (0.35, 0.85, 0.48, 1),
    "神秘的梦": (1.00, 0.38, 0.43, 1),
}


class GachaApp(App):
    def build(self):
        Window.clearcolor = (0.075, 0.075, 0.11, 1)
        root = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(10),
        )

        title = Label(
            text="[b]大白龙抽卡模拟器[/b]",
            markup=True,
            font_name=FONT_NAME,
            font_size="25sp",
            size_hint_y=None,
            height=dp(48),
            color=(0.92, 0.88, 1, 1),
        )
        root.add_widget(title)

        root.add_widget(Label(
            text="输入抽卡次数",
            font_name=FONT_NAME,
            size_hint_y=None,
            height=dp(28),
            halign="left",
            color=(0.85, 0.85, 0.9, 1),
        ))

        self.count_input = TextInput(
            text="100",
            hint_text="例如：100",
            multiline=False,
            input_filter="int",
            size_hint_y=None,
            height=dp(48),
            font_name=FONT_NAME,
            font_size="18sp",
            padding=(dp(12), dp(10)),
        )
        root.add_widget(self.count_input)

        draw_button = Button(
            text="开始抽卡！",
            font_name=FONT_NAME,
            size_hint_y=None,
            height=dp(52),
            background_normal="",
            background_color=(0.43, 0.28, 0.68, 1),
            font_size="18sp",
        )
        draw_button.bind(on_release=self.draw_cards)
        root.add_widget(draw_button)


        self.summary = Label(
            text="准备好了吗？祝你抽到大白龙！",
            font_name=FONT_NAME,
            font_size="14sp",
            size_hint_y=None,
            color=(0.9, 0.9, 0.95, 1),
            halign="left",
            valign="middle",
        )

                self.summary.bind(
            size=lambda inst, val: setattr(
                inst, "text_size", (val[0], None)
            )
        )

        self.summary.bind(
            texture_size=lambda inst, val: setattr(
                inst, "height", val[1] + dp(12)
            )
        )

        root.add_widget(self.summary)

        scroll = ScrollView()
        self.results_box = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(3),
            padding=dp(4),
        )
        self.results_box.bind(
            minimum_height=self.results_box.setter("height")
        )
        scroll.add_widget(self.results_box)
        root.add_widget(scroll)

        return root

    def draw_cards(self, *_):
        raw = self.count_input.text.strip()
        try:
            times = int(raw)
            if not 1 <= times <= 10000:
                raise ValueError
        except ValueError:
            self.summary.text = "请输入 1 到 10000 之间的整数。"
            self.results_box.clear_widgets()
            return

        cards = ["三星", "四星", "五星", "大白龙", "草履虫", "神秘的梦"]
        weights = [900, 88, 10, 1, 1, 1]
        pity = 0
        results = []
        self.results_box.clear_widgets()

        for i in range(times):
            if pity < 10:
                result = random.choices(cards, weights=weights, k=1)[0]
                if result == "五星":
                    pity = 0
                else:
                    pity += 1
            else:
                result = "五星"
                pity = 0

            results.append(result)
            line = Label(
                text=f"第 {i + 1} 次：{result}",
                font_name=FONT_NAME,
                size_hint_y=None,
                height=dp(30),
                font_size="15sp",
                color=COLORS[result],
                halign="left",
                valign="middle",
            )
            line.bind(
                size=lambda inst, val: setattr(inst, "text_size", val)
            )
            self.results_box.add_widget(line)

        lines = [
            f"总抽数：{len(results)}",
            f"三星：{results.count('三星')}    四星：{results.count('四星')}",
            f"五星：{results.count('五星')}",
            f"大白龙降临：{results.count('大白龙')}",
            f"草履虫：{results.count('草履虫')}",
        ]
        if "神秘的梦" in results:
            lines.append(
                f"隐藏彩蛋：姐姐降临！{results.count('神秘的梦')} 次"
            )
        self.summary.text = "\n".join(lines)


if __name__ == "__main__":
    GachaApp().run()
