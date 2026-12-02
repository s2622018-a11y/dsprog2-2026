import flet.testing as ftt


async def test_addition(flet_app: ftt.FletTestApp):
    tester = flet_app.tester

    await tester.pump_and_settle()

    assert (await tester.find_by_text("0")).count == 1

    await tester.tap(await tester.find_by_key("8"))
    await tester.pump_and_settle()
    await tester.tap(await tester.find_by_key("+"))
    await tester.pump_and_settle()
    await tester.tap(await tester.find_by_key("8"))
    await tester.pump_and_settle()
    await tester.tap(await tester.find_by_key("="))
    await tester.pump_and_settle()

    assert (await tester.find_by_text("16")).count == 1
