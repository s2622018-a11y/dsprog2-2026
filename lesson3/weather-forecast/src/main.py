import flet as ft
import requests

# 気象庁の天気コード完全対応表: "コード": ("昼アイコンSVG", "日本語テキスト")
WEATHER_MAP = {
    "100": ("100.svg", "晴"),
    "101": ("101.svg", "晴時々曇"),
    "102": ("102.svg", "晴一時雨"),
    "103": ("102.svg", "晴時々雨"),
    "104": ("104.svg", "晴一時雪"),
    "105": ("104.svg", "晴時々雪"),
    "106": ("102.svg", "晴一時雨か雪"),
    "107": ("102.svg", "晴時々雨か雪"),
    "108": ("102.svg", "晴一時雨か雷雨"),
    "110": ("110.svg", "晴後時々曇"),
    "111": ("110.svg", "晴後曇"),
    "112": ("112.svg", "晴後一時雨"),
    "113": ("112.svg", "晴後時々雨"),
    "114": ("112.svg", "晴後雨"),
    "115": ("115.svg", "晴後一時雪"),
    "116": ("115.svg", "晴後時々雪"),
    "117": ("115.svg", "晴後雪"),
    "118": ("112.svg", "晴後雨か雪"),
    "119": ("112.svg", "晴後雨か雷雨"),
    "120": ("102.svg", "晴朝夕一時雨"),
    "121": ("102.svg", "晴朝の内一時雨"),
    "122": ("112.svg", "晴夕方一時雨"),
    "123": ("100.svg", "晴山沿い雷雨"),
    "124": ("100.svg", "晴山沿い雪"),
    "125": ("112.svg", "晴午後は雷雨"),
    "126": ("112.svg", "晴昼頃から雨"),
    "127": ("112.svg", "晴夕方から雨"),
    "128": ("112.svg", "晴夜は雨"),
    "130": ("100.svg", "朝の内霧後晴"),
    "131": ("100.svg", "晴明け方霧"),
    "132": ("101.svg", "晴朝夕曇"),
    "140": ("102.svg", "晴時々雨で雷を伴う"),
    "160": ("104.svg", "晴一時雪か雨"),
    "170": ("104.svg", "晴時々雪か雨"),
    "181": ("115.svg", "晴後雪か雨"),
    "200": ("200.svg", "曇"),
    "201": ("201.svg", "曇時々晴"),
    "202": ("202.svg", "曇一時雨"),
    "203": ("202.svg", "曇時々雨"),
    "204": ("204.svg", "曇一時雪"),
    "205": ("204.svg", "曇時々雪"),
    "206": ("202.svg", "曇一時雨か雪"),
    "207": ("202.svg", "曇時々雨か雪"),
    "208": ("202.svg", "曇一時雨か雷雨"),
    "209": ("200.svg", "霧"),
    "210": ("210.svg", "曇後時々晴"),
    "211": ("210.svg", "曇後晴"),
    "212": ("212.svg", "曇後一時雨"),
    "213": ("212.svg", "曇後時々雨"),
    "214": ("212.svg", "曇後雨"),
    "215": ("215.svg", "曇後一時雪"),
    "216": ("215.svg", "曇後時々雪"),
    "217": ("215.svg", "曇後雪"),
    "218": ("212.svg", "曇後雨か雪"),
    "219": ("212.svg", "曇後雨か雷雨"),
    "220": ("202.svg", "曇朝夕一時雨"),
    "221": ("202.svg", "曇朝の内一時雨"),
    "222": ("212.svg", "曇夕方一時雨"),
    "223": ("201.svg", "曇日中時々晴"),
    "224": ("212.svg", "曇昼頃から雨"),
    "225": ("212.svg", "曇夕方から雨"),
    "226": ("212.svg", "曇夜は雨"),
    "228": ("215.svg", "曇昼頃から雪"),
    "229": ("215.svg", "曇夕方から雪"),
    "230": ("215.svg", "曇夜は雪"),
    "231": ("200.svg", "曇海上海岸は霧か霧雨"),
    "240": ("202.svg", "曇時々雨で雷を伴う"),
    "250": ("204.svg", "曇時々雪で雷を伴う"),
    "260": ("204.svg", "曇一時雪か雨"),
    "270": ("204.svg", "曇時々雪か雨"),
    "281": ("215.svg", "曇後雪か雨"),
    "300": ("300.svg", "雨"),
    "301": ("301.svg", "雨時々晴"),
    "302": ("302.svg", "雨時々止む"),
    "303": ("303.svg", "雨時々雪"),
    "304": ("300.svg", "雨か雪"),
    "306": ("300.svg", "大雨"),
    "308": ("308.svg", "雨で暴風を伴う"),
    "309": ("303.svg", "雨一時雪"),
    "311": ("311.svg", "雨後晴"),
    "313": ("313.svg", "雨後曇"),
    "314": ("314.svg", "雨後時々雪"),
    "315": ("314.svg", "雨後雪"),
    "316": ("311.svg", "雨か雪後晴"),
    "317": ("313.svg", "雨か雪後曇"),
    "320": ("311.svg", "朝の内雨後晴"),
    "321": ("313.svg", "朝の内雨後曇"),
    "322": ("303.svg", "雨朝晩一時雪"),
    "323": ("311.svg", "雨昼頃から晴"),
    "324": ("311.svg", "雨夕方から晴"),
    "325": ("311.svg", "雨夜は晴"),
    "326": ("314.svg", "雨夕方から雪"),
    "327": ("314.svg", "雨夜は雪"),
    "328": ("300.svg", "雨一時強く降る"),
    "329": ("300.svg", "雨一時みぞれ"),
    "340": ("400.svg", "雪か雨"),
    "350": ("300.svg", "雨で雷を伴う"),
    "361": ("411.svg", "雪か雨後晴"),
    "371": ("413.svg", "雪か雨後曇"),
    "400": ("400.svg", "雪"),
    "401": ("401.svg", "雪時々晴"),
    "402": ("402.svg", "雪時々止む"),
    "403": ("403.svg", "雪時々雨"),
    "405": ("400.svg", "大雪"),
    "406": ("406.svg", "風雪強い"),
    "407": ("406.svg", "暴風雪"),
    "409": ("403.svg", "雪一時雨"),
    "411": ("411.svg", "雪後晴"),
    "413": ("413.svg", "雪後曇"),
    "414": ("414.svg", "雪後雨"),
    "420": ("411.svg", "朝の内雪後晴"),
    "421": ("413.svg", "朝の内雪後曇"),
    "422": ("414.svg", "雪昼頃から雨"),
    "423": ("414.svg", "雪夕方から雨"),
    "425": ("400.svg", "雪一時強く降る"),
    "426": ("400.svg", "雪後みぞれ"),
    "427": ("400.svg", "雪一時みぞれ"),
    "450": ("400.svg", "雪で雷を伴う"),
}


def main(page: ft.Page):
  page.title = "天気予報アプリ"
  page.theme_mode = ft.ThemeMode.LIGHT
  page.padding = 0
  page.bgcolor = "#B0BEC5"

  # 1. 地域リストの取得
  area_url = "http://www.jma.go.jp/bosai/common/const/area.json"
  area_data = requests.get(area_url).json()
  centers = area_data["centers"]
  offices = area_data["offices"]

  # 天気カードを表示するコンテナ
  forecast_row = ft.ResponsiveRow(spacing=15, run_spacing=15)

  # 2. 地域選択時の処理（天気予報の取得と描画）
  def load_forecast(area_code: str):
    forecast_row.controls.clear()
    url = f"https://www.jma.go.jp/bosai/forecast/data/forecast/{area_code}.json"
    res = requests.get(url)

    # ★1. もし単体JSONがない場合（十勝地方014030・奄美地方460040など）は親コードで再取得
    if res.status_code != 200 and area_code in offices:
      parent_code = offices[area_code].get("parent")
      # 十勝地方(014030)のparentは"010100"(北海道地方)になっているため、実際のJSONがある"014100"へ変換
      if parent_code == "010100":
        parent_code = "014100"
      if parent_code:
        url = f"https://www.jma.go.jp/bosai/forecast/data/forecast/{parent_code}.json"
        res = requests.get(url)

    if res.status_code != 200:
      forecast_row.controls.append(
          ft.Text("データの取得に失敗しました", color=ft.Colors.RED)
      )
      page.update()
      return

    data = res.json()

    try:
      weekly_series = data[1]["timeSeries"]
      dates = weekly_series[0]["timeDefines"]

      # ★2. クリックされた地域コードに一致するエリアを探す（なければ0番目を使う）
      target_weather_area = weekly_series[0]["areas"][0]
      for area in weekly_series[0]["areas"]:
        if area["area"]["code"] == area_code:
          target_weather_area = area
          break

      weather_codes = target_weather_area["weatherCodes"]

      # 気温もクリックされた地域コードに一致するエリアを優先して探す
      target_temp_area = weekly_series[1]["areas"][0]
      for area in weekly_series[1]["areas"]:
        if area["area"]["code"] == area_code:
          target_temp_area = area
          break

      temps_min = target_temp_area["tempsMin"]
      temps_max = target_temp_area["tempsMax"]

      for i in range(len(dates)):
        date_str = dates[i][:10]
        code = weather_codes[i] if i < len(weather_codes) else "100"

        # マスター辞書から正確なSVGファイル名と日本語テキストを同時に取得
        svg_file, weather = WEATHER_MAP.get(code, ("100.svg", f"不明({code})"))
        icon_url = f"https://www.jma.go.jp/bosai/forecast/img/{svg_file}"

        t_min = temps_min[i] if (i < len(temps_min) and temps_min[i]) else ""
        t_max = temps_max[i] if (i < len(temps_max) and temps_max[i]) else ""

        card = ft.Container(
            col={"xs": 12, "sm": 6, "md": 3},
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            padding=15,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Text(
                        date_str,
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.BLACK,
                    ),
                    ft.Image(src=icon_url, width=60, height=45),
                    ft.Text(
                        weather,
                        size=14,
                        color=ft.Colors.BLACK,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Text(f"{t_min}°C", color=ft.Colors.BLUE),
                            ft.Text("/", color=ft.Colors.BLACK),
                            ft.Text(f"{t_max}°C", color=ft.Colors.RED),
                        ],
                    ),
                ],
            ),
        )
        forecast_row.controls.append(card)
    except (IndexError, KeyError) as e:
      forecast_row.controls.append(
          ft.Text(f"データの解析に失敗しました: {e}", color=ft.Colors.RED)
      )

    page.update()

  # 3. サイドバーの地域メニュー構築
  sub_text_color = ft.Colors.with_opacity(0.7, ft.Colors.WHITE)

  sidebar_items = [
      ft.Container(
          padding=10,
          content=ft.Text("地域を選択", color=sub_text_color, size=14),
      )
  ]

  for center_code, center_info in centers.items():
    office_tiles = []
    for office_code in center_info["children"]:
      if office_code in offices:
        office_name = offices[office_code]["name"]
        office_tiles.append(
            ft.ListTile(
                title=ft.Text(office_name, color=ft.Colors.WHITE, size=14),
                subtitle=ft.Text(office_code, color=sub_text_color, size=11),
                on_click=lambda e, code=office_code: load_forecast(code),
            )
        )

    sidebar_items.append(
        ft.ExpansionTile(
            title=ft.Text(center_info["name"], color=ft.Colors.WHITE, size=15),
            subtitle=ft.Text(center_code, color=sub_text_color, size=11),
            icon_color=ft.Colors.WHITE,
            collapsed_icon_color=ft.Colors.WHITE,
            controls=office_tiles,
        )
    )

  # 画面全体のレイアウト
  app_bar = ft.Container(
      bgcolor="#281A8A",
      padding=ft.Padding.symmetric(horizontal=20, vertical=15),
      content=ft.Row(
          controls=[
              ft.Icon(ft.Icons.WB_SUNNY_OUTLINED, color=ft.Colors.WHITE),
              ft.Text(
                  "天気予報",
                  color=ft.Colors.WHITE,
                  size=22,
                  weight=ft.FontWeight.BOLD,
              ),
          ]
      ),
  )

  sidebar = ft.Container(
      width=240,
      bgcolor="#546E7A",
      content=ft.ListView(controls=sidebar_items, expand=True),
  )

  main_content = ft.Container(
      expand=True,
      padding=25,
      content=ft.Column(controls=[forecast_row], scroll=ft.ScrollMode.AUTO),
  )

  page.add(
      ft.Column(
          expand=True,
          spacing=0,
          controls=[
              app_bar,
              ft.Row(expand=True, spacing=0, controls=[sidebar, main_content]),
          ],
      )
  )


ft.run(main)