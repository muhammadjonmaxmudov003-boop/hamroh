# Kirish savollarining umumiy yordamchisi: daraja tanlangach davlatlar sahifasigacha olib boradi.
async def yol(pg):
    """Joy → yoʻnalish → baho → mablagʻ → istak. Joy tasdiqlanadi (Oʻzbekiston), qolgani oʻtkazib yuboriladi."""
    for _ in range(8):
        await pg.wait_for_timeout(60)
        if await pg.locator("#v-onb [data-cty]").count():
            # «Yana davlatlar» yigʻilgan turadi: test istalgan davlatni tanlashi uchun ochamiz
            await pg.evaluate("document.querySelectorAll('#v-onb details:not([open])').forEach(d=>d.querySelector('summary').click())")
            await pg.wait_for_timeout(120);return
        if await pg.locator("#oHome").count(): await pg.select_option("#oHome",index=1)
        b=pg.locator("#v-onb [data-ob=skip]")
        await (b if await b.count() else pg.locator("#v-onb [data-ob=next]")).first.click()
    assert await pg.locator("#v-onb [data-cty]").count(), "davlatlar sahifasi ochilmadi"
