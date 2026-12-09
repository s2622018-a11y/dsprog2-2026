import flet.testing as ftt


async def test_weather_forecast_heading(flet_app: ftt.FletTestApp):
    tester = flet_app.tester

    await tester.pump_and_settle()

    assert (await tester.find_by_text("Weather Forecast")).count == 1
