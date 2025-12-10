from aiogram import types
from keyboards.default.buttons import *
from loader import dp


@dp.message_handler(commands="start")
async def bot_start(message: types.Message):
    await message.answer(text=f"Salom, {message.from_user.full_name}! ",reply_markup=start_button)
@dp.message_handler(text= "📞 Aloqa")
async def answer(message: types.Message):
    await message.answer("Savol va takliflaringiz bo'lsa yozib qoldirishingiz mumkin")
@dp.message_handler(text= "✅ FOYDALI KANALLAR VA ULARDA REKLAMA")
async def answer(message: types.Message):
    await message.answer("""@English_books_new - Ingliz tilidan barcha turdagi (Grammatika, IELTS, vocabulary, test va badiiy) kitoblarini topishingiz mumkin!

@Tarix - Ushbu kanal orqali tarixni oson o'rganing!

Yuqoridagi kanallarga reklama berish shartlari bilan batafsi bu yerda tanishing 👇

https://t.me/joinchat/RoDr_1utiTbt9T7C

@Elektron_kutubxona_kitoblarbot botidan kelganingizni aytsangiz 10% chegirma bor""")
@dp.message_handler(text= "🇬🇧 English")
async def answer(message: types.Message):
    await message.answer("Sizga ingliz tilidan grammatik kitoblar kerakmi yoki IELTS kitoblarimi? Tanlang! 👇",reply_markup=eng_button)
@dp.message_handler(text= "Go Back")
async def answer(message: types.Message):
    text="Asosiy menu"
    await message.answer(text,reply_markup=start_button)
@dp.message_handler(text= "📚 Grammatika")
async def answer(message: types.Message):
    text="https://telegra.ph/Grammar-Books-11-04"
    await message.answer(text)
@dp.message_handler(text= "📚 IELTS")
async def answer(message: types.Message):
    text="https://telegra.ph/IELTS-Books-11-04"
    await message.answer(text)
@dp.message_handler(text= "📚 Vocabulary")
async def answer(message: types.Message):
    text="https://telegra.ph/Vocabulary-Books-11-04"
    await message.answer(text)
@dp.message_handler(text= "📚 Testlar")
async def answer(message: types.Message):
    text='https://telegra.ph/Test-Books-11-04'
    await message.answer(text)
@dp.message_handler(text= "📚 Fiction Books")
async def answer(message: types.Message):
    text='https://telegra.ph/Fiction-Books-12-24'
    await message.answer(text)
@dp.message_handler(text= "🇬🇧 Ingliz tilidan foydali kanallar")
async def answer(message: types.Message):
    text="""@English_books_new - Ushbu kanaldan ko'proq ingliz tili kitoblarini yuklab olishingiz mumkin. ✅


@shaxzodtorayev - IELTS 7.0, Reading 8.5 sohibining blogi! 🔥"""
    await message.answer(text)
@dp.message_handler(text="📚 O'zbek adabiyoti")
async def answer(message: types.Message):
    text="Sizga qaysi yozuvchining asarlari kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Ozbek_adabiyoti)
@dp.message_handler(text="📚 Bolalar adabiyoti")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Bolalar_adabiyoti)
@dp.message_handler(text="📚 Jahon adabiyoti")
async def answer(message: types.Message):
    text="Yozuvchini tanlang"
    await message.answer(text,reply_markup=Jahon_adabiyoti)
@dp.message_handler(text="📚 Mumtoz adabiyot")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Mumtoz_adabiyot)
@dp.message_handler(text="🎧 Audio kitoblar")
async def answer(message: types.Message):
    text="Sizga o'zbek adabiyotidan audio kitoblar kerakmi yoki jahon adabiyotidanmi? Tanlang! 👇"
    await message.answer(text,reply_markup=Audio_kitoblar)
@dp.message_handler(text="Romanlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Romanlar)
@dp.message_handler(text="Qissalar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Qissalar)
@dp.message_handler(text="Orqaga⬅️")
async def answer(message: types.Message):
    text="Sizga o'zbek adabiyotidan audio kitoblar kerakmi yoki jahon adabiyotidanmi? Tanlang! 👇"
    await message.answer(text, reply_markup=Uzbek_adabiyoti)
@dp.message_handler(text="🌐 Romanlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Jahon_romanlar)
@dp.message_handler(text="🌐 Qissalar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Jahon_hikoyalar)
@dp.message_handler(text="Orqaga🔙")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Jahon__adabiyoti)

@dp.message_handler(text="🇺🇿 O'zbek adabiyoti")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Uzbek_adabiyoti)
@dp.message_handler(text="🌐 Jahon adabiyoti")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Jahon__adabiyoti)
@dp.message_handler(text="📚 Maktab darsliklari")
async def answer(message: types.Message):
    text="Sizga o'zbekcha darsliklar kerakmi yoki ruscha darsliklarmi? Tanlang! 👇"
    await message.answer(text,reply_markup=Maktab_darsliklari)
@dp.message_handler(text="🇺🇿 O'zbekcha")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Uzbekcha)
@dp.message_handler(text="🇷🇺 Ruscha")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Ruscha)
@dp.message_handler(text="🔢 Sinflar bo'yicha")
async def answer(message: types.Message):
    text="Sizga qaysi sinf darsliklari kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Uzbek_sinflarbuyicha)
@dp.message_handler(text="📔 Fanlar bo'yicha")
async def answer(message: types.Message):
    text="Sizga qaysi fan darsliklari kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Uzbek_fanlarbuyicha)
@dp.message_handler(text="🔢 Sinflar bo'yicha 🇷🇺")
async def answer(message: types.Message):
    text="Sizga qaysi sinf darsliklari kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=Ruscha_sinflarbuyicha)
@dp.message_handler(text="Maktab darsliklariga qaytish")
async def answer(message: types.Message):
    text="Kerakli tilni tanlang!"
    await message.answer(text,reply_markup=Maktab_darsliklari)
@dp.message_handler(text="📚 Islomiy kitoblar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Islomiy_Kitoblar)
@dp.message_handler(text="🔍 Lug'atlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Lugatlar)
@dp.message_handler(text="📝 She'riyat")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Sheriyat)
@dp.message_handler(text="📥 Kitob o'qish uchun dasturlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=Kitob_dastur)
@dp.message_handler(text='♻️ Takliflar')
async def answer(message: types.Message):
    text='''Botni rivojlantirish uchun qanday takliflaringiz bor? Yozib qoldiring, takliflaringiz albatta ko'rib chiqiladi!


P/s: Taklifingizni yozib "Done" tugmasini bosishni unutmang aks holda taklifingiz bizga kelib tushmaydi.'''
    await message.answer(text, reply_markup=Takliflar)


@dp.message_handler(text="⭐️ Botni baholash")
async def answer(message: types.Message):
    text = "Bot faoliyatiga baho bering! 👇"
    await message.answer(text, reply_markup=Botni_baholash)


@dp.message_handler(text="🤖 Botni guruhga qo'shish")
async def answer(message: types.Message):
    text = '''Botni guruhga qo'shish:

Botni guruhga qo'shish uchun quyidagi link ustiga bosing va botni qo'shmoqchi bo'lgan guruhingizni tanlang. Guruhga qo'shganingizdan so'ng bot ishlashi uchun admin qiling.

LINK: http://t.me/Elektron_kutubxona_kitoblarbot?startgroup=ru'''
    await message.answer(text)


@dp.message_handler(text="↗️ Botni do'stlarga ulashish")
async def answer(message: types.Message):
    text = '''Botni do'stlarga ulashish:

Botni ulashish uchun quyidagi link ustiga bosing va ulashmoqchi bo'lgan odamingizni tanlang:

LINK: http://telegram.me/share/url?url=https://telegram.me/Elektron_kutubxona_kitoblarbot'''
    await message.answer(text)


@dp.message_handler(text='👤 Abdulla Qodiriy')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAMHaSaOVqLrws4XR1f8ilw3R0CLj8cAAqQAA-sfhg0KzT0G9fQZizYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAMIaSaOViZSFLt3LyUBDUFbJWac0KgAAncAA35ScVBglSMTae7FEjYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAMJaSaOVq3s_bfZFh6A8CAuVNV7_HkAAnYAA35ScVBNPOiVt0oLnDYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAMKaSaOVpCCkQ-8PtonTydp3XcVqMoAAkwJAALvRFhQ0aZIn-vxOQs2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAMLaSaOVlLINQkL7Aqy49H7UDkuKAsAAngAA35ScVDytrCIQyke6DYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAMMaSaOVkiFycNbBWHlAAGZlFkCbt-dAAKHAAO4VmUFUyEb_vlvP_s2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAMNaSaOVgZzOWcsA9wDJkc8249kjSAAApwLAAKbFJBL1sl3wHxT1wQ2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])


@dp.message_handler(text="👤 Cho'lpon")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAMfaSaPgmgVl_ZBOpPrco3Xs4DclrsAAgkAA19jBBBLYnbTxaNynzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAMgaSaPgvVblEW6Vyd0j_aSMViSO5AAAq0AA8vPLA29bO0eIDG1hjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAMhaSaPgizs58q1v4e7aSW3RVeoivIAAogGAAKly1lKJyvvdyriz1o2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAMiaSaPgkByBx8SvqLcNXOirAS6rREAAk4JAALvRFhQat1NjsOpTyk2BA", "type": "document"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Oybek")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAANVaSaRq4G0CZskQZGLzAEUAZU0mRUAAv0BAAJ-UnFQGQqbYPutjrE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANWaSaRq-pTfzvzibBbu48EqGmoSZYAAvwBAAJ-UnFQHuLJYbDYgiQ2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANXaSaRqzzhHuJ3cOjprUJtN9evs80AAggCAAJ-UnFQHKbZjPk4ndE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANYaSaRq4wfFXcl5P0VnH2KCk0zGHEAAk8JAALvRFhQBX2Bvc9Wb3A2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANZaSaRq1IZ9fwG3Z2KpXeXkMjTUioAAlEJAALvRFhQDhcRV1yO3Gw2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANaaSaRq5Ts2f9R1Qa01XigPyHLe0MAAj0IAALC_4hQqd8vp-SUr-U2BA", "type": "document"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 G'afur G'ulom")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAANdaSawAopyb2BgeavpwBcQK3WOofoAAlQJAALvRFhQ2G8emVntkzQ2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANeaSawAh38J27qKu187s3t7bdRBdUAAlUJAALvRFhQK67CxhVGl1k2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANfaSawAuQ2F27_YiyfF7vO92OE4H8AAmwAAxAYkFAU5EWhmnGjejYE", "type": "document"},
        {"id": "BQACAgIAAxkBAANgaSawAiB6-Q1KC0Mv7hA0oiXx0csAAnECAAKuhNhIHGJbz72F7TI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANhaSawAknySYbh8U0cCQJOnATaEM4AAiwDAALhYRBKFv2X27rety42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANiaSawAiPUQI5SSpKAmC2D-hhrcLIAAuIDAAIC1pFKDrFa341YhQABNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAANjaSawAgnnBEk82Dz44xgN9YDvgpsAAokAA1__IUtY1VqWifioIjYE", "type": "document"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Abdulla Qahhor")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAANnaSawWGpTHlEfLQGaNmedRaVYF9AAAnAAA35ScVAY7s5TeqzNqjYE", "type": "document"},
        {"id": "BQACAgQAAxkBAANoaSawWN2SMJQ2UTkPeEd5Ob7i3RwAAnQAA35ScVBHEV-3rnQnVTYE", "type": "document"},
        {"id": "BQACAgQAAxkBAANpaSawWOWfhbfcXAmDS6KuQ_Q8HUIAAnEAA35ScVARYAdDlxOfozYE", "type": "document"},
        {"id": "BQACAgIAAxkBAANqaSawWNS9kngGP3jSXXj7W0gUZtcAAkcBAAJAe_lK2Rb6XjQAAb0vNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAANraSawWOMt0eTiiM28kYgFxAPFe_8AAu4FAAJ67GlJqqPyNrpZIUQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANsaSawWO_GM_lA8JrlzfiKIdS2PzQAArUDAAIG_jFKlDtaMjbhuWE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAANtaSawWNs-CJQWqUOGJic2wnGwN50AAnUAA35ScVBuC5O4dBAF8zYE", "type": "document"},
        {"id": "BQACAgIAAxkBAANuaSawWOp5ISBCJQJ6NKXeoSkTauMAAhkBAAIttjhJmSupfAj73g42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANvaSawWLGRCunIDDCDtrvpPhCagagAAn8LAAKbFJBLkqcQvySXoQE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANwaSawWIp8kDIoXOGuHs_6iEne_kYAAoMLAAKbFJBLnRQcEAvFab42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANxaSawWHXQCLVhjOVNIqfzxaZZdqgAAoILAAKbFJBLZSm1a071lqI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANyaSawWA-YZ0qmo7uykEJOI41vDH0AAoQLAAKbFJBLN-Tqc-pyHhQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAANzaSawWKxncspQtN2pWOZxE9ymKq8AAokLAAKbFJBL1TpH1zntsi82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN0aSawWElrHSXcoJkS9ZWw9fHyX4gAAooLAAKbFJBLwjkkf6Gjxo42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN1aSawWHV4Jo3pjV_Nuihjr3wRbdEAAosLAAKbFJBLL_6HfYjNpmQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN2aSawWOai4RTTSAI98OCkt8e-qj8AAowLAAKbFJBLpiTrVVxesE82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN3aSawWHeRPo5QONKJgLNoY3WqGjIAAo0LAAKbFJBLPDly1PzceXE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN4aSawWGeD_ELwoJvbH_XRZRWQ5MoAAo4LAAKbFJBLXnI7GiprZI82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN5aSawWC0ys74YN24nOIoUcBvGEA8AAo8LAAKbFJBLqCImZrwJ_wU2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN6aSawWC3sOzBjQVrt8qQIsIqwQ2kAApMLAAKbFJBLBMau3-eKKXU2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN7aSawWI1pFmS747KVWJ3gx6N5ze8AApsLAAKbFJBLZwJ2eWL6Cqw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN8aSawWMhBd0h89S5nko5XjNbZdeMAApQLAAKbFJBLCXG0i7dNAAHyNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAN9aSawWIHy-jeXPsNhOXrcMZwJjK0AApoLAAKbFJBL0-9P7Aus8I02BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN-aSawWGW4pYzqnJO1U8Lt6Ltn8ikAApgLAAKbFJBL7HJAqdTT3U82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAN_aSawWIjDuoxpp7NsRjo_DAkJgyUAApELAAKbFJBLGRhWfkW5duI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOAaSawWAS2KpMcYznzCb1mOenRhFEAAs8IAAJCTXBI1rGq8H5Otoo2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOBaSawWKvhui-PbkXmxtSjmcF2UBcAAlcJAALvRFhQR9nfYPWjiJU2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Said Ahmad")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAODaSawogEqhc44-Ch5v8acbolzPuEAAgsAA-zFiElJIG-aUhWgXDYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAOEaSawosIbL5f--jsZL4Kg0gzwXAEAAjMCAAJ-UnFQrTqlAAG4qtRANgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAOFaSawovPx3n0rYAXc-lKssw8xmcYAAjYCAAJ-UnFQhIqm7fi4bAE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOGaSawojKJuGaP5ftyTCCbKiaoAAGyAAIuAgACflJxUPTOQZcInTO_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAOHaSawokpb4-2bF_V75SHmvF3xUP8AAgEAA2EZ6UlkBcieMoIlSDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAOIaSawojTS9FwWs-loUWyXK2IKRT4AArkAA8vPLA16EZF3RKTCFTYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAOJaSaworV3VDibd7k2jGxB7SlhRg4AAjECAAJ-UnFQhjRelHAn-Qg2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOKaSawosFu2GSCHxlH5cKRGCNai2QAAtMBAAJ-UnlQ5mINTZPxnb42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOLaSawov7rgCxspNDElZ69CYc5gDIAAroFAAL9yxlJCKWtDCw_kOc2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOMaSawooenUchuIGPtTkbc9veGEOMAAoMFAAKpbTBJ5ndDhCAb6Mk2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAONaSaworOFhLawi_ilvKF2-vYGkZkAApoAAxAYkFChIjk8teH3DzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAOOaSaworuoKLlWKVvLXoKX0-MmvXwAAi8HAAK7JgABS-MsDc_hfm8iNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAOPaSawora3ugqDNvEWfasimUesd_gAAjUCAAJ-UnFQlxGh62dnJno2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOQaSawojG7DnzurvvRXSNDR8eVMV8AAjQCAAJ-UnFQgNZtJnZ7KH82BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAORaSawopr0QDMi1173EYbVTfbeBocAAjICAAJ-UnFQmeVj-XtmiSQ2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOSaSawor6MZa7_ZTYieP2nMaG_AyMAAjgCAAJ-UnFQt-A1oV-Fx8M2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOTaSawoox0xle2RG97Wf1aAuyCbz8AAlwCAAJDUchK36DJ9VxvOZ82BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 O'tkir Hoshimov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAOVaSaw6i16_CtrXQWch5nCwOXDVxoAAvkBAAJ-UnFQ47f-lVHqJfg2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOWaSaw6v8SlkMCi0HGicSdOTtuizQAAvsBAAJ-UnFQ-i6Ilz3eaaI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOXaSaw6lrU9D1zlO3XjofgZsotmVkAAhcAA_kfWwfg7ql-gJu_0TYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAOYaSaw6o7smnGpgiDmvJI7ac7k6jQAAhECAALM0pBLZfStym9im4k2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOZaSaw6pt6RiPr39RnUc7WwDsEoScAAkoDAAIBdvBJnOGzkhMJHJM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAObaSaw6qUNIsccfBKAlI_suZKG4CQAAgMAA19jBBBLa_wY1GQ_qzYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Pirimqul Qodirov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAOfaSaxJ28qvoxWsyAkCBWk5-CI22AAAgsCAAJ-UnFQdR3yQNzjE982BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOgaSaxJxpK3cHVNeM5XwLhMWbgcp4AAgoCAAJ-UnFQQYGazteXAAEDNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAOhaSaxJ3fOd1-8LceKfEByOVjcaxoAAgwCAAJ-UnFQtUnxJmR5KZw2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOiaSaxJy0mmrdoC39OukmWsgITCZwAAg0CAAJ-UnFQxZrPPWKZTUk2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOjaSaxJ0rTuTSIqIdO_TXAbPGSU54AAg4CAAJ-UnFQ8UExW91G8og2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Asqad Muxtor")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAOmaSaxSYbLN6QFHRinHw9yccG-LmcAAp4AA18tqEl34A5dnsPybzYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAOnaSaxSTf9yUaCMPMg-AABHK9qQv_8AAK1AAN-UnFQmzCiYxNNqvc2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOoaSaxSWLkNxw5iX70EWqMBrAJhWoAArEAA35ScVCyI3IsnfpExjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAOpaSaxSR1GBb5mGiLiXqcS_N9q9f8AAo8CAAJ5tSlKQ29elpyOKLM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOqaSaxSXqLZRspiWWrPq1x9Tgn9NgAAlwMAAKbFJBLfAENvBnvZn02BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOraSaxSRbzj34WNiMk2_grLFVvDoUAAl0MAAKbFJBL8mSVUD9_Ta02BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Odil Yoqubov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAOtaSaxffquTbhirEKm0l27fV9JSuUAAh4BAAIQ8TFEk042Prji53Q2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOuaSaxfYUlYX7l02i7wB9y6F9N-bUAAtcBAAJ-UnFQs1cqAAHttyqONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAOvaSaxfYns1vp0ATosq2sBVnjHHPsAAlgCAALBRDhKUsQL839TN6g2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOwaSaxfeh6rkmAFQJ6jjD56b_SBU0AAlkCAALBRDhKHmddIhLkmx42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAOxaSaxfYCzF-jjj_U0WPjmvJxKQQ8AAloCAALBRDhKwa6qLk_kZHc2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAOyaSaxffqYGL5va_MugkVQNoxwII4AAtABAAJ-UnFQO8SEkGThpkw2BA", "type": "document"}
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Tog'ay Murod")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAO0aSaxyYpasSZAz_YiCb_JH4ocVEEAAp4HAAJSHgFK1bwsmk-qlPY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO1aSaxyZchxmfS7RGxg8TfiMfJPFUAAjwEAALlnhhKL-zZQGd1pjk2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAO2aSaxyRy6XnlYnQcTAAGDkaRpQLG7AAJqAgACflJxUAe7hzdD4XJMNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAO3aSaxyXVisY48SUz2Uo244VuGWMwAAlYDAAKTi9lK8sUAAbgbLs_ONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAO4aSaxyeiD9IXdj5El3EKLwOj31dMAAlcDAAKTi9lKTrwLLDYeBpA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO5aSaxyW4vylIGJaxJgGybDteMr7cAAlgDAAKTi9lKchjWD-uc4yc2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO6aSaxyVrLElxQo0LL8Oot5CrYaUUAAlwDAAKTi9lKTe58aLUN_eQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO7aSaxyc_CU-fqZlAGnmPKMmgf0A4AAl4DAAKTi9lKF8q170qUX3o2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO8aSaxybwF6x6a1od8aL4VYsaEtecAAlADAAJ-MthK1zYqaKg9njw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO9aSaxybahZbzR-IGkqEV6CsxLKW4AAlkDAAKTi9lKTl7uBRrWqWw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAO-aSaxybxDhox_ShtZZAP96UAzUGwAAl0DAAKTi9lKbPOyJv8mQz02BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Tohir Malik")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAPAaSayCkdvrGTc39IPQnNXMD3gFjYAAtcDAAIPCjFINoc62B8_fIw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPBaSayCvhsAAGJQVYvzEiey22JX8ybAAIjAAPZFSFJY0E1Yrd9ar02BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPCaSayCoPssZWUivtzKfvs6eLZweAAAnMAA-wZGUnbNVHT2963oTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAPDaSayCnngEwMxdj_TRSeKwLSSMSMAAj0BAAL5H1sHgrefzZJtuws2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPEaSayChLAAvIAAaVJPXIFooUDoQUtAAISAAMbcalJgwU3BcM1bnk2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPFaSayCmHV6pPwtTXEges1J8CRCicAAs0CAALWSChIK2fLx7W47ZA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPGaSayCjRqB5tFCoEXUawseBz_TLcAAiQAA9kVIUnGML31tv7UJjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAPHaSayCmd8BrEk770bVp_EdP1xpGYAArIBAAK38yBKKONU8sjyOx42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPIaSayCq2JhJohWiLv0PvU2B90C3QAArMBAAK38yBKuY3hlqDPBTE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPJaSayCpjsbO3Wq2hM6OTRt9f1m04AArQBAAK38yBKJ5nKT4AgZ_k2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPLaSayChF9kFYQ6Q9jZT8cHM8BSREAArUBAAK38yBKlGGMWUZw_uQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPMaSayCjiTYWOB4aJlPnmuPunb8VoAAn4BAALOrchIdtA5nUGD0UM2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 O'lmas Umarbekov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAPPaSayOVZAhCYoWxt1gMToQHwqdCAAAmQBAAL5H1sHaAdRXFs9J9g2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPQaSayORDfgX_9DZFegQW69aFO9K8AAm4FAAL7ZplL34iqPXxcv102BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPRaSayOe8UopxasHn_HeKfr2YRl0YAAjkDAAJSFZhJiwxsYfCNYCA2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAPSaSayOYVP71cfA5U9tWhTWGBe6-4AApQAAxAYkFCres_HFw2eijYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAPTaSayOcxH1IkJjmmw86Wxx4IMUVkAAucBAAJ-UnFQA8zo3QZretY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPUaSayOQQM36GzAw-GFz0hdt8Zk5UAAhYGAALnRHhKpX8guU7GZdw2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAPVaSayOec5rad3IjJ9EJq0zFwknOcAAuUBAAJ-UnFQj4fPESZcN-I2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAPWaSayOeIiW3tfd7z-9NWuT-yKlkcAAuMBAAJ-UnFQmczap2CT-kQ2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAPXaSayOSJ-d31HD75hq4F_o7sNRaQAAuABAAJ-UnFQB7BfRMuyo482BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAPYaSayOSbGeH3-xhsu-yYolJzcvGgAAuQBAAJ-UnFQH0Tl8ahS0aw2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAPZaSayOUvK6AFOtNJVo_TRAzmp0S8AAuEBAAJ-UnFQefx_JhS4pwY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAPbaSayOcXyeR1aNfIu2sm5YmQI1ZYAAt0BAALpJqBJRK1sPbihcP02BA", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Lev Tolstoy")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIBpWkmuexuXeiSXki5h0a8Ud_gtSKxAAL3AwACT24BSXG-6BQN6CVPNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBpmkmuexGVMGbaK7vorVTvrW8Y_feAALTAAMyqzBJmrh6EQIY_ko2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBp2kmuew5KwdZ_V0sK5pILJo1eR9VAALUAAMyqzBJh01_RSzqwiA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBqGkmuexY8wgSeeUvCWsVtKjYXvLDAAKYAAMttjBJdtMwhYc6sjQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBqWkmuexPAAHO-ukz4h6zCE7QyiNMBgACmQADLbYwScJYXo7r0VoMNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBqmkmuezIB-9tKwcJyqovD2gX6ZVPAAKaAAMttjBJUH643cWItkY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBq2kmuezVhBzS_yBHAzUPHZmCkuigAAIUAANfYwQQYrJkbjI0NAQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBrGkmueyHk_euRjTar2xbMyfo4wmpAAIVAANfYwQQtq2UeZQrlkI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBrWkmueznmgISMi5-z4ZTu8FF1htlAAIXAANfYwQQqByGkmXjj742BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBrmkmuewMyWeHGNr55raJoz__SC0TAAIWAANfYwQQ0Q_yOul5wIU2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBr2kmuezqp7YnBEZpd3WwYvpEbMUxAALhAgACizAwSsWpV1KRwyTnNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBsGkmueyGJ5sqEt53_4wqY1GBwzACAALUAAPLzywNwNc25YawHeU2BA", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Aleksandr Pushkin")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIBsmkmuhnh74JS0imLTvmwHdE7jY6WAALDAwACBv4xSmRjTOA4WYV2NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBs2kmuhlwr6VJ0n1_bkENiIsXpu10AALlAANfM6oODXolPgVBOzk2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBtGkmuhlS6_FdLD82TP6PZjGbbHTPAAL2CwACmxSQS2NxijTqRSe9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBtWkmuhlz9GXN3qxA7t9eGuFt6KfQAAL3CwACmxSQS582h8JbmRU5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBtmkmuhmCcD60CYai7-JkbFUTDSztAAL4CwACmxSQS3kObM5o_lleNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBt2kmuhnGLBOf4DHyTm4SWyvZF_IVAAL1CwACmxSQS06sXvlNOkfHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBuGkmuhm8xiaR5OUtplY3ZJ3CxVtZAAL5CwACmxSQS0e3wrLzoJ1hNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIBuWkmuhk0wccO-2kTw_Dh7F1FkwL5AAJ5AAN0FpBQCEX59VNzkls2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Fyodor Dostoyevskiy")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIBvWkmukWsrzWhbvBTaLAd4H6GSJ9aAAK1CgACG3CZS2yRSFUPy83JNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBvmkmukXNu8_OPgAB36_g2gABcwqWr7kAAsABAAJwdxhK-c2Z-3EY8F82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBv2kmukUCY7av0olDWI9u4A2Wag2pAALBAQACcHcYSuXkBa2rDqLXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBwGkmukV8pY4PP2ti5De0KcBJdJXRAAIcAQACXzOqDsmgXBHF69rwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBwWkmukWbWshK_iEn9Z3rNaQh_tDnAAJ6GgACU7H3A1wcj-ZXS0rRNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBwmkmukW0r5RxXYIRqXGDuQ2c172HAAIDAAMIUrBJsPe47Pbdxpw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBw2kmukVUYzH-Kf_zzwoBKEhTY4SQAAIdAQACXzOqDp0T90LldkZuNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Mixail Bulgakov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIBxWkmumwnf3XNoy_I0EuLB9aiuoWwAAJ7BAACMMdhSN8TZlaIrLlbNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Chingiz Aytmatov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIBx2kmurz6PK70VHGCEIpFgz4UsGJjAAI8AwACdqQAAUv--igEFQHqzjYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAIByGkmurzV2qOtXk2t5tnwzkdm9iZHAAJiAAN0FohQjmFu92gGx-U2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIByWkmurxqKLMmNKhzKrWwAhykrdMXAAKoAAMYDDFLih9UAkm9gpc2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBymkmurz1bzytkTe0RkA-u0Izkb55AAJKAgACFpOhSZS-tcs2u8OfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBy2kmurydCacJ-4dm-2eQm04mcvA3AAI3AwACUhWYST45eoO6cQLUNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBzGkmurylKE5ISaTiIPQgYoxqofSIAAKHAQACpJ-oSVAxVYYHcS2SNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBzWkmurymw05dhBgfXDpTElAqgJLLAAJoAwACdEL5SXC89oUjkjlMNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBzmkmurx4w2G7vyPlydx3VZQOyTjZAALIBQACafdAS00kYoBrEcAxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIBz2kmurzIhXM0Sno8tTOJ-O7iG-rTAAKsBwACwCAYSfgjztwAAfZvUDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB0Gkmurw2wIkFIl9sUMiH-Wy8B7wbAAIqBgACY7gZSZipYbocLWoSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB0Wkmurw1f3o9b5o4VDWkcmM8sH7TAAITAAOjlYMLrlvnLk89Y7k2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB0mkmurwdyHCTThK7oyMN64joXsdTAAKHAgACooq4SuqZ_qgtLl9hNgQ", "type": "document"},
        {"id": "BQACAgEAAxkBAAIB02kmurxqDwABvTseDXftIAIesaVMsQAClgEAAv-MmEYw4lKyIeokJTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB1Gkmurx9QT0HknDojilH0EIfNp6uAAK3BQACN-IBSWKGcvHCLeBmNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB1Wkmurz9_P8nOx6YcJGEe80c5qqXAALdBAAClzuhSf99t4DXOVokNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIB1mkmurx1gCWD5tbtdmxp2IRuCkr9AAJhAAN0FohQhAT6U5DEMGM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB12kmurwSQ_Bz_8YLODmN8u8wJ7lCAAKcBwAC0DGQS49JprkHq8ahNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIB2GkmurzdVJAlJAL40DFn7v7Rbxl_AAJkAAN0FohQrG6taRRsCR82BA", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Nodar Dumbadze")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIB2mkmuuBwzN-d2ygrHGlrTddGENRuAAJYCgACy7pJSIrzxDSZfcicNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB22kmuuClj_gKlyuR60HmmbaDIWZ-AAJSAANmvIhKggh93ij2dFg2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Jek London")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIB3Wkmuvwzl_jKVVCxfwchbtubicijAAK9AgACwbFRSmoIpBavXIfENgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB3mkmuvx0wK146dRPYWCLswQlvbYjAALZAAMvbjlJg-FLNjiyvBs2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB32kmuvxYTIStEcwYX6RS1GhHHeuFAAIsBgACCaQpSX4b6Etmpp9YNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB4Gkmuvy0vjodvWOca0X7SIXHWGaiAALpAAPLzywNzW0Q5m5FS482BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB4Wkmuvx4Dj3NzJ3LAUD87qcvfKpdAAIRAwAC7w4hStes0g6ndb6HNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Gabriel Garsia Markes")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIB42kmuyAY-cnuSuRoZHG-l4AbSMxfAALXAgACUsfISjnvr3cCTW4wNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB5GkmuyDex2HKTw81s4a7OX-BkiH9AAIfAQACXzOqDg24JMl_n2JENgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIB5WkmuyCyKdTmEWSlPIATZfSdY8GvAAJjCQAC1qZoUA9v7QkxKzWvNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Alber Kamyu")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIB6Wkmu0V_Mx_91Zl8RjNG_DvWxX7SAALuAgACebUpSla4wstpog51NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB6mkmu0UgqXukQEEZJo0AAV6MzL6PEwAC7wsAApsUkEsewcYuTf9JsjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB62kmu0XNEqFQQpiYQDbzqTH1arM5AALxCwACmxSQS_-n78SkVUk0NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB7Gkmu0Xqk8Qh0IxkUBRF4llvFDQPAALwCwACmxSQSwOzKfPmIlBaNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Kobo Abe")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIB7mkmu3Z1UdKaFNCGmRFzeibyOER1AAKOAgACGl7oSscacrIJdlOLNgQ", "type": "document"},
        {"id": "BQACAgEAAxkBAAIB72kmu3ZsWoXC7t3I5RnFiybIgsciAAJUAAMxPKlE9W2vPlMGjgI2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Lao She")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAIB8WkmvXbPmP3H0O_BWF_PWRs6E1TBAAJgAQACDg_gRBpBqtKZ1QRWNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Artur Konan Doyl")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAIB8WkmvXbPmP3H0O_BWF_PWRs6E1TBAAJgAQACDg_gRBpBqtKZ1QRWNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB9mkmwe28D9uTTSBsNdp3rnJBDL63AALDAwACRl3AS52P_8Q-dWxuNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB92kmwe1jXcEH-g9yechKWoJkmD6_AAIRAAPwT0BLtyK4S-7Q0MY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB-Gkmwe2-QTSCkpzHoagqx41h5Qu5AAJWDAACmxSQS6d4MLKtZ9lvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB-Wkmwe1VnCkzDPA4a0UKnu_KsKbJAAIDAAPW5OlKMX5jBXh-kao2BA", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Agata Kristi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIB-2kmwg4zIj_9TOYDoMLMrNSrR9JZAAJBAgAC1jthSmqESMylZcGSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB_Gkmwg5F1Jp8A1aE1qHzzg5urc8uAAI9BQAC_AWASJ_G0-glG_zQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB_Wkmwg5HR7jQVgcrIMVT2lhe7osrAAL4AgACXUJpSi8r6Tew2dOLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB_mkmwg4v5dRyLdDV88K8Qy1IuDsnAAJzAgACooq4Sla5RF1qnlKCNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIB_2kmwg4rdrT-sg9ORzpcCsNfxOA_AALIAwACs-NgSoAzBNyARTTqNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICAAFpJsIO99mCkhB3tG74Tp078IgJTAACYQMAAkGHEUhxYTODpFxYgTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAICAWkmwg5TXosI0L9Adu_p8cXk6r4AA3cFAAL3o9hLOXO6zEb4ieI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAICAmkmwg4X3w5fhMRxRHd5SS3RJqq9AALrAgACebUpSlaooaBY0tMSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICA2kmwg7cYJCu8_T6NslfOB8uyBW5AALKAQACh8BpSYTA25Sg400cNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Gi De Mopassan")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICBWkmwjFJ2SKoUnX8QQiodUDG97IgAAJ6AAOrJzFIKyWHmHyqMtQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAICBmkmwjGPJx9A_se7PmalC1ZdKhkZAAL-AAOVP7FJiXRh_vakD_o2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAICB2kmwjEjdbFEv47Ni6dbxawWXtABAAKKAAOo1rFJfbOIlA0G7gw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAICCGkmwjGJzCGJcLMxjyQE3xtDqvyoAAI4AQAC4x6oStZxdAlMSx5fNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICCWkmwjGD8diezSYIlamp3m0KRQt9AALLAwACwmNpS43ejiVKHBPxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICCmkmwjGVGdFPciwhKnvNY0hxI17lAALvAgACeyjJSqHJOaDczk7DNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Onor De Balzak")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAICDGkmwqTQgcnzNHhvcMRYlhfGUXIaAAJaAAN2sHBH2Isd_eQngJ02BA", "type": "document"},
        {"id": "BQACAgEAAxkBAAICDWkmwqSq3WyJ6S2NCshDNe2VTxJSAAJ4AwACc_NoRIn1Hwh4SCQBNgQ", "type": "document"},
        {"id": "BQACAgEAAxkBAAICDmkmwqTQE_6wqEehzPuHbOla5v-yAALRAQACYMSRRO9682GevTlHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICD2kmwqQeHGScunbveJdzatF5posXAALGAgACxXNRSOUN1xGZbAsbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICEGkmwqRroHgC-yOC1PTptm1ySs3kAAJtAQACXzOqDv1ik-fv6JphNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Ernest Xeminguey")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICEmkmwsf3X-Dwd6Qmfi8THTKlNeQOAAJEAgAC8n4xSUlYns0yni8CNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICE2kmwseYyClyZJdyBbl0ne7OB44kAAJqBAAC1JEwSKq1T1kEZxkJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICFGkmwsfjxtX3aBzawOZuLrmZwqzDAALcAgACMjf4SBdhdvAELTaVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICFWkmwsepm6E8vjuI2zt2_L7znnOOAAJnAgACTu34SPB9D7ItZTRVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICFmkmwseoMLgrKjT7bIzYTWf5AAF5sgACbQIAAk7t-Ejyzxd2un6t1zYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAICF2kmwseXF-PqiZIaWisQ9j-fL3R-AAKNAwACJ-EJSh0sudu6yT09NgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Jeyms Joys")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICGWkmwunuadEXeZXCiRgtnmhLH_2BAAKNAwACGfyhSm-bUFSCJfnbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICGmkmwunTrs406P3eqBdiN2sJzRefAAIeBAACfX6uBXcGGHb4t_nBNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Jonatan Svift")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICHGkmwxBUPy1GjlmtGok9PyrryDDNAAIeAQACUoTgSWd1A7qr5CLTNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Jyul Vern")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICHmkmwypbeEtrHb7aySyTjv98QZnKAAKdAwACobsAAUqt8v6qUFn7xTYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAICH2kmwyrmvI0jOdtBkNGmSYtFykiuAAL3BgACYDw5UFSfmJlg9HyvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICIGkmwyo_Cnle8mzSpsXg83fRnfhlAALlAAP2y7FKixWggYjI9Vg2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAICIWkmwyr4Y-8zGGKPGQGL_iTWo3qeAAJPAgACQD04SKFQNOhAk8saNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICImkmwypopEzJt41xD4e5bwMBSRd1AALSCAACQk1wSPKG6o1_H0LcNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Somerset Moem")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICJGkmw0JblmONve43IQuCmZDMNgmdAALOBAACfX6uBWMqUPsPoQ05NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Robindranat Tagor")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICJmkmw2Bpoxl2WV8dL_5QiEkpoZ_JAAJ2BQACh_LxSfFAjW2qiIx0NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICJ2kmw2CrNV1AaHYQ-Fda9JmxjpXaAAKQBgACVMrhS967_PZVPlS3NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📚 Ertaklar")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAICbWkmxKOZ62Bwz0R1pYlgeXFvcj2BAAKbCQAC1qZoUD_WtrgPImidNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICbmkmxKNC5kEbGNalO0SZag7fo_vwAAKdCQAC1qZoUDOBSdSXixMLNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICb2kmxKPzv1KcgCBd8UIjiCmtqnXkAAKfCQAC1qZoUExVsZXrWwGJNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICcGkmxKNg_AH-zVxHosxvb8pYhNeTAAKhCQAC1qZoUGlvofHCavHpNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🤓 Qiziqarli kitoblar | Bolalar ensiklopediyasi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAICcmkmxPHsOZuji0N8oO7BGaF8ZOhDAAKjCQAC1qZoUE3L50zmZCDANgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICc2kmxPGpSfbcYbiDx2RhVPANcRt_AAKlCQAC1qZoUIl4A3by2x2eNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICdGkmxPEUOUXkhNxHLjaoVx579vuAAAKnCQAC1qZoUInEyd-COoyPNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICdWkmxPHvj8H5Uk24_E2Pu81ybsNPAAKoCQAC1qZoUOF3yCi_TpU4NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAICdmkmxPH7ryryDBEU65S9fPqHmmxUAAKpCQAC1qZoUAAByiTD2bveQTYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Abdulla Qodiriy - "O'tkan kunlar"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAILqWkqA0Wkd7f8RwGKF4XlPyJfe7gFAAKyAwACXx8QSixpcoixojEfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILqmkqA0U-iiw0gEDH8Mz6HgQ_IK_LAALhAwACXx8YSgJPc4IPkoxhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILq2kqA0XCP0m5WuVcka3VZV3-RXwtAAKuAwACjRZBSlwB_ith7hmPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILrGkqA0VRbBzUTT-YjKO43H2sdeRHAAIbAwACjRZJSg7CqsO14HRmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILrWkqA0Xw6ZqwBlcAAUgBhJPfasvewAACHAMAAo0WSUq2CorMZ5BVljYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILrmkqA0X-kMy4IffFz2lLlypXjb0OAAIdAwACjRZJSgUOzF7NlElPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILr2kqA0WvYok1yGO2ap7vmNBvU7YEAAIeAwACjRZJShpuSbMZjYUmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILsGkqA0WwQ-Bx_hxERzgUpk5QspMbAAL-AgAC-ghJSuLxTwJK91JyNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILsWkqA0XfqCtoW2-NxU4CwilfN4XrAAIfAwACjRZJSv2Fj2eI5j8oNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILsmkqA0XGML_HhJRufuI3r1-zaYIjAAJCAwACrohJSrWe9BXvqH6YNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILs2kqA0XRdVAl4PZ0nk59UBs0GSrEAAIgAwACjRZJSh_uqDF7PdtQNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILtGkqA0XHCqfKnGClb2hbNVZ4Bea2AAIfAwACqSVYSu4bGmc3mqgoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILtWkqA0VWJOuuRLggbo1fjosuopx9AAIgAwACqSVYSoaUjALX02zWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILtmkqA0VWLtxJzqHD7upA81DmHhbAAAIWAwACDkpYSovmEB5JP3abNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILt2kqA0Wa8TeI8h1GUM8o5rfIiIanAAIjAwACqSVYSkT7SxHd2dRZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILuGkqA0XOekUr05FkAAEkZEDij7LiCQACGAMAAg5KWErW7EEbZWpi3jYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILuWkqA0VmIlSrXo_f1-uii4uDuJNRAAIlAwACqSVYSi0tb0shQAhqNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILumkqA0VNfpwuEAh5EoYbB9M0bv-0AAIaAwACDkpYSr0aOOqjTxM7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILu2kqA0V5Nk5Q8NaKS25qtoTUp8IEAAIbAwACDkpYSsIWORAoHUSiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILvGkqA0Vz5lg3NGhSrj7JXw2FOHZuAAIeAwACDkpYSsh-Fqm8nNCGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILvWkqA0WctARhgqTFo_ifz1gG-H8cAAKKBAACwCFhShtnpYCtTbayNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILvmkqA0VQD3xoRLaySfWwjXiaL587AAKLBAACwCFhSgUSq_l6JMzfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILv2kqA0Uz9YWP6CfDrimRNtTBVZoOAAKMBAACwCFhSs-Z-3aHXs_8NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILwGkqA0WFdVGM7JyNe9bflXv5kgW0AAKNBAACwCFhSvbXKm8J-FvRNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILwWkqA0XVVwaSIVEpilZybuth2o4PAAKSAwACDkpYSpGcF5fftqt8NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILwmkqA0V9g3PrD3EAAccbHsUK4NI_sQACkwMAAg5KWEoEoIy7J-E1BjYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILw2kqA0Vblr5jZ8dax4aRvr_U7DQEAAKUAwACDkpYSlWxn8P3OSkmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILxGkqA0Xts2tkeL87Yxt624NSezSAAAKOBAACwCFhSrSqF-6mTYFfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILxWkqA0X746UBVAsvyDekqW7-Tk3uAAKWAwACDkpYSrbfSERCXYXcNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILxmkqA0X_dYafOKIm0-n3TSv2wZWZAAKXAwACDkpYSg5iL--AcjYwNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILx2kqA0XeYcA9lKRb6YKlsEDyqlqwAAKYAwACDkpYSjg4FIJPZW_yNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILyGkqA0VbRfJmbtc-i9gsiFqVhJaSAAKZAwACDkpYShy-frl3Lgw7NgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Abdulla Qodiriy - "Mehrobdan chayon"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAILymkqBHNkEt43n13r8t8ZTuHMaTxfAAIkBAAC5Hp4SLhQtAAB4NgydDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILy2kqBHMprb7T-ei5GFOQKzHa5JNEAAIlBAAC5Hp4SGZocEyuGs97NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILzGkqBHNi7VUsgJMYxXR8ot9S_x6dAAImBAAC5Hp4SM3GuPDr8riXNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILzWkqBHPevqpJyIYkHyius0mzWv7uAAIoBAAC5Hp4SEDysp7DNbNCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILzmkqBHOA4kKxJ3FUki5V5wv_bfFMAAIwBQAC0F55SJkI2CFSUgJiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAILz2kqBHNn8oVc_DpJ-sz0uHGyQT6wAAIrBAAC5Hp4SNu51xeOJ1j7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL0GkqBHNaC5m6Z3X5-acdzf9yYNy2AAIxBQAC0F55SAABYxZxzW1KazYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL0WkqBHOn3A7eDSxVZWOnOx4-wAriAAIsBAAC5Hp4SPGMNzgvPmWNNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL0mkqBHO-Q9Z1wCV4QAbDhfpQZGa5AAItBAAC5Hp4SAn9RMM_PCLkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL02kqBHPbQkX2-krOTIbxOaFvbv7OAAIuBAAC5Hp4SN6FJSBLOLueNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL1GkqBHMsN63k20qSH37NTYFil26QAAIyBQAC0F55SOftgKsCyGhmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL1WkqBHNsc4jy6-iO2BceIdLBp6q8AALwBQACEYl4SEKo-rpSBFCTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL1mkqBHNDfEPejEw8Jnf6gM7wy-wnAALxBQACEYl4SOnhZngzKm2vNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL12kqBHNuYJQhthhFlixoIkiuBMiTAAI0BQAC0F55SE7lJRlcDEgSNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL2GkqBHOtYIYw2sjiUJbJw78D3dVFAAIvBAAC5Hp4SDxyWKrR-AABHDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL2WkqBHNF3RfOAhfNb0ORGv7AvYSFAAL0BQACEYl4SON6JxkX2w6hNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Oybek - "Navoiy"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIL22kqBQFDamtRDw4Y0KmbTFsCvgEJAAI_BAAChSrwSokrt_2aB0NiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL3GkqBQFiiZzz8erKLei8UEnMTvVmAALLAgACmZnwSjEEKyHQ4ubXNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL3WkqBQFEOPMmI_X-P1a59xFPNIr6AAJABAAChSrwSpj0IUesRHkWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL3mkqBQHGK09LBZ6j0mVK6OYAAcj_xwACQwQAAoUq8Eoh8xJZ-p1CTDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL32kqBQFdoqMovJ61-Qiua8KtAAFR3QACRAQAAoUq8ErPN7oE0Z8PXjYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL4GkqBQG3QKsPIhoPjZPwE-612mIPAALeAQACPuH5Sq4xLg63NwWwNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL4WkqBQH_vrfqtoMexqytAAETiu9ZbQACRQQAAoUq8EqkdP6USxeV3jYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL4mkqBQHjjt0XdIzTtq9GE-PWY5eqAALfAQACPuH5SsvYquLOdTTeNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL42kqBQGkA8K07JuvO7Ax_gizUBebAALSAgACmZnwSgJoBUN0PWBeNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL5GkqBQHtK28JPH_mpkBhsVaUQikeAAJPBAAChSrwShYMLXJWRCdoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL5WkqBQEpgNG0wvZjV1MWkBk_9grpAAL7AQACPuH5Sgs4PV6ufwGzNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL5mkqBQH7l3toucshRhf9ZytKELseAAJRBAAChSrwSqEAAX36aV2rGDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL52kqBQEwJIZ3Qvco9anBiX6BhQeCAAJSBAAChSrwSisBgGZrcCtaNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL6GkqBQFUSKLR_7M0F8KpuAaFQPg1AAL8AQACPuH5Squu-eSBqDBMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL6WkqBQHiAZwWsuaoeX2iKzDJMRDvAAJTBAAChSrwSkmQki0TkKKkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL6mkqBQE84FlcA1HRHnB7ZWPrg7dCAAJUBAAChSrwSqKKCnATjyEYNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL62kqBQGzd_E_HaKESE6WW8ilm3cRAAMCAAI-4flKHl-b6PqEPNg2BA", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL7GkqBQGqKkYkx4jexat53H5xKtc4AAJVBAAChSrwSrVfbFDGxuZPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL7WkqBQHJRCU9fwzNyvxRN6p1zw4gAAIBAgACPuH5ShzkxT2lEszdNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL7mkqBQHhjJGgaRGY7fCDNNfWa2puAAJWBAAChSrwSgNm0CPSB_aiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL72kqBQGEjzR5Fcr25BS1ZrWZKmLqAAJXBAAChSrwSuztwnZO1aZ-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL8GkqBQFqp9iLp8dQkkd7A-QrDQjHAAJlBAAChSrwSh0e16-s3JNiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL8WkqBQFh42yHfhHpvMGlUGGNVUffAAJmBAAChSrwSlVeyGVPDbuKNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL8mkqBQHs67MqAg4YnFMQNutCj9knAAIQAgACPuH5SioIjtp_W4WBNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL82kqBQH3SMfgX9ag7NM05ScMMELmAAIRAgACPuH5SjQmJeNgGTLDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL9GkqBQFDT0p2bpwXv_SHJqZt0WMpAAL8AgACmZnwSuHJQ5MNrIATNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL9WkqBQEhThzbZ-pOZX89JJUdBgHyAAJpBAAChSrwSt45CSRL6wHmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL9mkqBQEwEhl7OC2S6xyF6A5wmtbBAAJmBAAChSr4SrPaCtTVRDu5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL92kqBQHJjrL3oPz50ndhzQ4hEiyUAAJnBAAChSr4SiOn8nrN52kUNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL-GkqBQFKgl97-f-dAAGRbHJJw8ijvgACaAQAAoUq-EoFeP2jTnfswjYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL-WkqBQGHAx6RiuXU1U3GwFv0ToIZAAJqBAAChSr4SvUNSFySGMsFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL-mkqBQHzGe80ll4MPfK6K4-TderoAAJrBAAChSr4Sjn7S4IySQHrNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL-2kqBQGe1bKYMLDk8mIlLDLK7S1fAAIcAgACPuH5Si-b4TVM8fqDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL_GkqBQGKB33N0eSOUuLj45EbqJaXAAJsBAAChSr4Sj3EsGZbI4v6NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL_WkqBQHgcAS1h0RCN4QmrNljRkLbAAJtBAAChSr4SvfMPmrUzAABhzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL_mkqBQEhkj-gaV_IjsgwUPYBc21oAAI6AgACmZn4SlsGu2ESZnGbNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIL_2kqBQHiKUH3NkrYN2Y3cQVoLpedAAIVAgACT7z4Shyexf7h8RvzNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMAAFpKgUBuATgdeN3k4MGh1mqIXR_QQACbgQAAoUq-Eo3zELGyNberDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMAWkqBQH14oa75vlScfnNgCNRh30jAAJvBAAChSr4SsCOXn2j8830NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMAmkqBQEYzLjlsC10T_uy6dopKzJrAAJRAgACmZn4Sh1R3val_470NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMA2kqBQF2PJFNbsUJIedE_Q9somPbAAJ7BAAChSr4Sou0ifvfKht8NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMBGkqBQFKF7nL8kqOPHOlE5saD6O7AAJ8BAAChSr4Sof78AJSLT_XNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMBWkqBQEzChbiuKrc8sAKqB4SZ1viAAIjAgACT7z4SgZnZgfcnR7hNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMBmkqBQE6pGDgV3v-HvaXH78WXUdmAAKABAAChSr4SiTTHxIjRtmCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMB2kqBQF6AYODXoYrAaoT9OvobKnoAAJXAgACmZn4Sn2VyadJDYu9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMCGkqBQFh8VnHwzBVldQmOHPQk9h1AAKBBAAChSr4ShsFt5vrir96NgQ", "type": "audio"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Pirimqul Qodirov - "Yulduzli tunlar"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIMhmkqB8LiL2O3ErGa8mZjiV7OOCyyAAIQAgAC_2BJS3mx8fD6cfaTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMh2kqB8LOVIDk7nnwxaktLRSTSWTtAAKJAgACoQVAS-woY_5KMmrRNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMiGkqB8LKTJomFpkBE9kTk0R0F_moAAIdAgACoQVIS5yusnemoWSWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMiWkqB8LgTQlj0rQQ0LuiY5VX5DOlAAJeAgACoQVIS8fJ8HNibztDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMimkqB8KtQI6JX_XSF2LZ-EoCIDB0AAJfAgACoQVIS0p-kbnW1aohNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMi2kqB8J_gWu3lNqgsHsBSqblj_67AAJgAgACoQVIS5DcUeGUFv_uNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMjGkqB8LSmTc80ROAgPgVtvQpGvceAAJhAgACoQVIS6qgiGyQUCCENgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMjWkqB8L_Xrm5mmJJbfHOU-luJiruAAJlAgACoQVIS7iQh4oCoIKuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMjmkqB8JWVR_u6O8EVOX-8OVMeVftAAJmAgACoQVIS8RWsi_CB4oAATYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMj2kqB8JRvDZmkDy5UaCK5HRrnkovAAIkAwAC9SRIS8ZdhuBuGmbgNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMkGkqB8JpUcJUAoeYn0HMW6gFFe3oAAJXAgAC_2BJS_sFEye4FboCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMkWkqB8JEwBk7VnKPRrLupGSNM7atAAJYAgAC_2BJSweNc3SkwjXINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMkmkqB8Lp5ZyvQOKbxgqqEJEGSrViAAJZAgAC_2BJSxMj5ERGr4i9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMk2kqB8IzTXHNWESsVdtP_CsBnDg5AAJaAgAC_2BJSyKRdryeO_ICNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMlGkqB8IEbHcS32p0ltLCvIh_dWkVAAIlAwAC9SRIS1_fBKOUQbegNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMlWkqB8LTDDr8WvlZFwrzPmSJ-2q-AAJ-AwAC9SRISzUXjOEIsA1ANgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMlmkqB8KyOV4Mq3C9aZvvuLBJQ76fAAKAAwAC9SRIS-30yjVhZfi-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMl2kqB8LsEsYHnjkX3XyK-ORe-S2kAAKuAwAC_2BRS5_u0kIgSJxaNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMmGkqB8JbJHGjqcSavjZv5I1gqyn5AAKvAwAC_2BRS32Me0mLhp5gNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMmWkqB8JAokl6lQjDAAGtDMOh8epy1QACgQMAAvUkSEvEPzDklU5jFDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMmmkqB8LgBcKyMuBcKqKj--_5muPMAAKCAwAC9SRIS4ih5Z9uGNhXNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMm2kqB8JlbyqxyfBaPFCR24ls6KlOAAJZAwAC9SRQS8PWcbcTx-eONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMnGkqB8LQ_LxyD2BtIXS5AmOxQoBdAAKiAgAC_ONISzW03PtnZLt4NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMnWkqB8KN0sAm-6KlScXY50I6yXaPAAKlAgAC_ONIS2Q6TGYE5H_wNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMnmkqB8IvpcGD8A6MUzdM-kHO2g7eAAKnAgAC_ONIS25lCdRdsQ1uNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMn2kqB8Jp9zRiweuLsqohKt9L1AqVAAKoAgAC_ONISy-31MnT2OaUNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMoGkqB8LDPpJQPmdMrDT7GwJhsskwAAJxAwAC9SRQSzLQ8kjFhtFENgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMoWkqB8JQVD_Q_9_vg3CbdAKmne8gAAKpAgAC_ONIS8_s0XvC0vSMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMomkqB8Lj47n9yiTHXpKPwHzopfIMAAJyAwAC9SRQS1I8cf_rnFZ1NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMo2kqB8L5B4twigzeudEUnCFPFIAgAAJzAwAC9SRQSzLTz9T-ct3RNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMpGkqB8IrwDgUhgk92LNuEmRVnk_yAAJ0AwAC9SRQS97LSeQnztgiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMpWkqB8JYRhdq6-2hJjNw2PufC_wTAAJ1AwAC9SRQS9MlGTOtkR0LNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMpmkqB8JgXAn8Vb5ASnM-FoCDQAcfAAJ2AwAC9SRQS3IZ9RsGp00sNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMp2kqB8Ku-g7MX47imFYrW55bOSMMAAJ3AwAC9SRQS8QepZwrjbgaNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMqGkqB8IXIFehwz8gHQy84z-3VejcAAJ4AwAC9SRQSwIb1BNfjNFINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMqWkqB8KYK9HXkAABf9TAGIW8ZTQm0gACeQMAAvUkUEvv2Iy8tJHvHzYE", "type": "audio"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Said Ahmad - "Ufq"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIMq2kqCF_qXrxFGblkg3xp4EwQY8FiAAIcBAACAX6hSw6i8MZpWfcmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMrGkqCF9zze04061jph0POBMzrwPQAAIlAwACeS2ZS1NRRF9T1IFpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMrWkqCF-A9WG6bQ8YZdXSdQABjyuf2AACIgQAAgF-oUs3A0QRsgUfYTYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMrmkqCF8af2AJR-Tr9uYxX5lexzLfAAIjBAACAX6hS8tOIgL9yG1sNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMr2kqCF_kyoaThhz8yLe7ijgofnjmAAIkBAACAX6hSwS_Tto5amBGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMsGkqCF8mgJ3e3yMBYcSk2F1eQOWRAAInAwACeS2ZSwYo_RSxCigXNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMsWkqCF86Kd1goBDIdXoZfl92Nd5cAAIlBAACAX6hS0t4U_cFfZt6NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMsmkqCF-px7l-8llDi68e93nf5ITjAAIpAwACeS2ZSwE8FAI0sAnhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMs2kqCF_AF6d_HSgHzp8O7WXOLoc4AAIyAwACeS2ZSyWbKBuL3z_BNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMtGkqCF8lUYh9ASbFrJR-jf6_l1ksAAIqBAACAX6hS0YCzlmE-_zxNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMtWkqCF-i1upqLU3zo0RvW1Pilk7jAAIrBAACAX6hS3RMb_0D65LTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMtmkqCF-pRsWMDG8_4IPs4DZ4DU40AAIsBAACAX6hS2Or-v3ApDdgNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMt2kqCF_w_AGyV8rW3KfvFeaYr0ZyAAK1AwACuaCpS4fNMWshd9BpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMuGkqCF9bWFzPi8jMaD8eRTdjPz1QAAKSAwACAX6pS4vEKozJ9oJSNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMuWkqCF_twQu277CD4Mx8HtD8ZAq0AAK4AwACuaCpSxT4RYZPXBDnNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMumkqCF_Z0i-WtMsqytG0Yq3fMcjrAAJmAwACLEGpS7OC3lsuJ0lFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMu2kqCF-g-od6Myymm_63Hze2I3z6AAKUAwACAX6pSwc3gLSBui3SNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMvGkqCF9SQdRPHjDms9RnCRzS4LaFAAJqAwACLEGpSwlqGyshUeg3NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMvWkqCF8V_8adFlBPizESxpCzkFFNAAJtAwACLEGpSzEHPBekz53lNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMvmkqCF_ukIvZI-MC4j9ZLKHNwt3SAAJ1AwACLEGpS3uCIOUbPEI5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMwGkqCH2DVzd4vmjY_DcLS9NZaeWrAAJ4AwACLEGpS87NQiskyCuvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMwWkqCH3QlPNC1PKmuyi5y_Vg61ogAAKkAwACAX6pS6OgcLvUIjB7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMwmkqCH0N9i2V4VmaGzaQoN0T3-d7AAKEAwACLEGpS4wdzwABm43zPzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMw2kqCH3YOYIx5yMpSbNde_IhKlCTAAKHAwACLEGpS2ZsFr3EUCyTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMxGkqCH06t9in6wIwVFGs31tIKMf5AAJmBAAC4aa4S50QGBlZdti5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMxWkqCH317O_C6aDjjKJCKxbTQF4kAAK7AwACDDi5S9qd0XX3XcYtNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMxmkqCH2uHcWzYka-OcRw7xCJF3xqAAIdBAACgAy5S3nMe6GByngwNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMx2kqCH0IuLp6yYTrXOQmkVpNM2AkAAJoBAAC4aa4Sz4VYoRjpMKANgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMyGkqCH10ZG7CZsHz7pBWFyr3m6oBAAJpBAAC4aa4S8GS_bCZ9z2NNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMyWkqCH1DAXsHo0XgvU5L3tSOcieJAAIeBAACgAy5S-LehJnMjbFaNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMymkqCH3BxRtF_FUOtNlOLA6XugraAAK-AwACDDi5S0U5qqKSWI3INgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMy2kqCH3L7b_-xrza53uoc9q1iMvHAAIhBAACgAy5S-qxyubJHEszNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMzGkqCH2zyVafB6MHDbQ44kroapAEAAIiBAACgAy5S6nvEGJai9HUNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMzWkqCH0WiClDZeYgaCCbVIJsfESjAAJrBAAC4aa4S0cauRcPIXjvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMzmkqCH3GSrWpW_LYlDfPVgkSEbqMAAJsBAAC4aa4Sx9PHSgrDVuSNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIMz2kqCH3O3WYg1mk66wrLEwtcz0CoAAIkBAACgAy5SwuPOplFLUTONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM0GkqCH2eAAGb6TRs7nux3lkiKS-TFQAC3wMAAgmAyEsUHgnFhZtYYTYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM0WkqCH3GHEQAAYUmExjUKkC0SUhUwQACswMAAuGmwEt4IHwOKU_znDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM0mkqCH3UqSbGVvkM_P6X-Cm4lVbvAAJiBQAC0jnAS-rCy0ZpRL2CNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM02kqCH0NpbceyK02J-lnMN9JcYDlAAJjBQAC0jnAS2wZ8bLdF88vNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM1GkqCH1M-tpGp6_tnXhQg_PGTfMfAAK4AwAC4abAS-wbW77Qgzw-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM1WkqCH2Rui-Dd546I8i8OrHeDQVAAAK6AwAC4abAS-n_IQsFXLv9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM1mkqCH2T8elu4zCTN0zcE8k5BUXRAAK7AwAC4abASxazfscCCt9yNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM12kqCH0csuvuTNE2bNIvXyo4Gi3LAAK8AwAC4abAS-8TgKhHTeoyNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM2GkqCH199mf87vS_yXqv89a-Z7vSAAJlBQAC0jnAS_07VqnPT_VONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM2WkqCH0CNC9-Duec1-RBqWawpLs1AALhAwACCYDISzUAAd6S1Yxj8DYE", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Tohir Malik - "Shaytanat"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIM22kqCVPKfdiEvAPgcfc5dp8wXDvkAAKaBQACw-apS7V57cVpsaQyNgQ", "type": "document"},
        {"id": "CQACAgIAAxkBAAIM3GkqCVPdPK14ajN4nzuSkNtqkqFCAAL1BgACc7bISwGrA__6Ht0eNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM3WkqCVMFJxhQ4ZRkLWc8JGrbv36IAAIpBgACZB7JS1vMiwoQu11HNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM3mkqCVOm-tDezgjmdxWqdJRrCIcSAAL2BgACc7bIS_xjnKvfyUd3NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM32kqCVPkUBZkcR6H-jPI8U3tehq-AAL3BgACc7bIS2CATcms5PEHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM4GkqCVPbQw3gQ4ekkSdG_BAzCvEhAAIrBgACZB7JS4ZH-umjmN9uNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM4WkqCVP1sulQcCi1QScirV-nFkZzAAL4BgACc7bIS1bxF5CBQOITNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM4mkqCVMyt_uPlnILGfq-ddiU-j5VAAL5BgACc7bIS9J1SRNxe59DNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM42kqCVMdpOhrTwTzti3qmCMBRUcCAAL6BgACc7bIS-NCElh_VykLNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM5GkqCVPCgWJBD6Hx4vPdgoHO-RQtAAIsBgACZB7JSwGiv5M0mfq0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM5WkqCVOgH1cGm8hWQ8l1YCHOdNoCAAIuBgACZB7JS-7wOTTgWpTcNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM5mkqCVM6TjhtPBEp5h13EPK27rTBAAIwBgACZB7JS73eduNCiS9DNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM52kqCVMnqa9TVqvyhumSnfZvBYcBAAIyBgACZB7JS3nwWqIy2QhHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM6GkqCVMtpzGYJkGLj_FRuZvd3LAuAAI0BgACZB7JS1DAB4OuI2cWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM6WkqCVPWacloz5wLsYaMZx16KX-IAAI2BgACZB7JSx55ZxOccYHpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM6mkqCVNfNAIi_r90fAZD3Gaw0ylXAAL-BgACc7bISxhkmtOhCnjqNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM62kqCVOunCDJxq6UKG4PJpvJb7zyAAI4BgACZB7JS2uccfUfGZkYNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM7GkqCVOlqwkXFI2teaWNozY0864ZAAI5BgACZB7JS78WknVYbCfFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM7WkqCVMbGxxVYrpOFNa0oymcoWZ6AAI6BgACZB7JSx8RLo6liXbrNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM7mkqCVNl9ue5SUJCGbQN4H5CrhvQAAI7BgACZB7JS6_vj0ZX_dj7NgQ", "type": "audio"},
        {"id": "BQACAgIAAxkBAAIM72kqCVNrGFvtGz3VPXvWF218vrLGAAKcBgACwGiwS3Ol-kPYv2-oNgQ", "type": "document"},
        {"id": "CQACAgIAAxkBAAIM8GkqCVON-CFRUNhdrlEoJ-bJ0Hf8AAKpBgACZB7JS0sJRagP5_U_NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM8WkqCVNi4Q4WxPkaUvfPDGbGFiRaAAKqBgACZB7JS43q9nI59SQdNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM8mkqCVM7kiRuHOZZAvFYrPydhIDNAAKpBwACc7bISxlmz2AGXgTeNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM82kqCVOuz3g3qUUdbazFS4nyRpBeAAKsBgACZB7JSw7g8WtiddebNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM9GkqCVMXzpuuvG5q2eAX1IYn-Ze2AAKtBgACZB7JS8aCsMGMctIGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM9WkqCVMoShm7dJHRbidxTHVADeb1AAKqBwACc7bIS1nYXSa9ljAaNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM9mkqCVNrWqCt1jRV1Bx4Bx_NXQPVAAKuBgACZB7JS6aYAAHxzU-zIDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM92kqCVOA-cVo5PIje3GksoUkl8utAAKrBwACc7bIS68kwsL1A1gDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM-GkqCVN0WrLPdRm71WxbL81XOWLGAAKsBwACc7bIS2OtFIGwi1WDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM-WkqCVNCNIwub_PaCoF2LLN8YihSAAKtBwACc7bIS0-uE9OrguenNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM-mkqCVOFNHvq-ENmr27IEZdm8otgAAKuBwACc7bISw-P8GymuVkBNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM-2kqCVN9LQkyVlfWIXAxXq_CPMn-AAIxBQAC4aHIS_-K_HLrHe5RNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM_GkqCVMEeBbsMcltE1yk2Pyn0fckAAK3BwACc7bIS_T6sji3RXcqNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM_WkqCVM6IfY0_H8YruMgJDAWtZd5AAKvBgACZB7JS6lpEc3hkEDvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM_mkqCVMIU9HbTpYPyKmBokNo9l8DAAK8BwACc7bIS4kGDcrxm2uWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIM_2kqCVMtz3H_-PUVBVhaPcRK78szAAKwBgACZB7JSzuXA8iy-fyTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINAAFpKglT1LWBX4xfJz7aFH93GB6tfwACsQYAAmQeyUv1dD_WXaLzgzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINAWkqCVMTLYQPgoQKX0PfOV1C0iLxAAKyBgACZB7JS6-e1e1fgn5ONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINAmkqCVMpgIHheQacv_a7uzed5fLuAALBBwACc7bIS3s967SRpimCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINBGkqCXjk_3kqdkoVzY62VSs8f6kHAAJyBQACZB7RS9FnZarfLgyXNgQ", "type": "audio"},
        {"id": "BQACAgIAAxkBAAINBWkqCXju1I-Z2ioK9oP8xC6NRMnxAAJWBgACw-axSwAC8SBJoEo6NgQ", "type": "document"},
        {"id": "CQACAgIAAxkBAAINBmkqCXiX2FUZW88nJIYHQd015vKKAALYBQACGk7QS_mzisEVIrLHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINB2kqCXiH7iBu_VUOSPYpuNochyVMAALaBQACGk7QSwSi2qCONPG4NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINCGkqCXiMblXjuKjz0KfPrZjqDVanAALdBQACGk7QS5KGPZPhZo0RNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINCWkqCXjy3ZgorwxNC6BfXBGAo1eBAALeBQACGk7QS3PU1b2-_pLoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINCmkqCXh7z14eoumcCnRv4PxZWQPuAALfBQACGk7QS1OdXidj1i9uNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINC2kqCXjAwAnqDyATUroSkJowYg-7AALhBQACGk7QS-e3NPOtKzy5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINDGkqCXhJE1l6IXqMWl2VfjV7LCr1AAKHBQACaqjYS4amJNIc__dhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINDWkqCXg2tAJRjKbd_x4PGa3t-OuQAALjBQACGk7QS-usWwRqhKQFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINDmkqCXhsQt91Ed0ycpLVvGTRl1f9AAKIBQACaqjYS92yAz6v25eWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIND2kqCXjfN4dApG3Vv77Gho_VtTPtAALQBwACGuDYS_QNeX_PQPrZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINEGkqCXgVxrb5TIDUwn6PFTnebwgsAALlBQACGk7QS9EpjLnHtMBYNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINEWkqCXhm-HtHs_u6PclebgOaRNL-AALSBwACGuDYS4rjHfWO0K9eNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINEmkqCXg9LJUPtTbUjPG7ffGif48hAALmBQACGk7QS4xHpHSRmo3xNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINE2kqCXirTVDzIYvOUNUKqUw6CKrEAALTBwACGuDYS9S2Ux-mB_1mNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINFGkqCXh9P0cxbKQKqrUZ9Iam6zQnAALnBQACGk7QSzG_fow6sgsAATYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINFWkqCXiJ8JRwQ5eBxe6cRNu-p1dSAAKKBQACaqjYS6evQ_rhVEBZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINFmkqCXiY8I3sAk7XnTtbis6MZ0XPAALoBQACGk7QSwABnK6yP_UmYzYE", "type": "audio"},
        {"id": "BQACAgIAAxkBAAINF2kqCXjVC_SP1cTyPKwPVb2eiJRVAALABgACwGiwS4YM7srsoGF7NgQ", "type": "document"},
        {"id": "CQACAgIAAxkBAAINGGkqCXiTOgcZ7eEnAkLBCEhx3QhDAAIFBwACnQboS8HphJnJ1iPvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINGWkqCXiH4mqxRWES9_IEW57d78AmAAIGBwACnQboS6KEKi2aEhlANgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINGmkqCXhVroC15UWuzxg6HyDMu5CDAAIHBwACnQboS0PFhjG8ATwHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAING2kqCXjtWdxBaepOP8Ww38HJfwcqAAIKBwACnQboS1ncoGTDAUkvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINHGkqCXgXvkOvWXc4O6cGwmaGRf3GAAILBwACnQboSy98jNM3vDmcNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINHWkqCXhD8-71rubwv84-QHcy_hMeAAIMBwACnQboSwABrUCHQjBBkzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINHmkqCXgScFUj1iw0NexAg9dxG3_VAAINBwACnQboS-HCh9o64b4HNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINH2kqCXiSCrcJ6cZyJJeMl-wmd4n4AAIOBwACnQboS0V6fp-m-oQKNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINIGkqCXg7cASQ7Kc4koAz1Cv3DN7WAAIPBwACnQboS3-WmcWoC2iLNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINIWkqCXg1hayEmae3VAFvwniRuQ-gAAIQBwACnQboS5a64ieZm0wqNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINImkqCXj2KMZJTN0bftgC7zPHRIcHAAIRBwACnQboSyMwJXymuUzyNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINI2kqCXg-zZ5on5mg04sCo730aTdGAALiBQACGk7QS5esFEuOKnqLNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINJGkqCXhc_-eesz7KUXQxdn3kBazFAAITBwACnQboS-4Trzsx9EFINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINJWkqCXhhFRfOGQYD3Lu0A4I8r6u-AAIUBwACnQboS6jOPMMgTj0tNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINJmkqCXiyhEXVVaDCAcZ2TWEKpt9yAAIWBwACnQboS5cvFRIHW8PgNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINJ2kqCXhtOFr8SSTx0XV1FkIfhAXKAAIXBwACnQboS5IucBimg57WNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINKGkqCXhi8MKUg92YOCiYhUmQCnFRAAIYBwACnQboSzM5-pO2XMqSNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINKWkqCXhwqDA8s5CZEWqU0BRnPaDSAAIaBwACnQboS-d1EAWHBy2MNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINKmkqCXhh3t-nlH2IfuZYdRJlRaIsAAIbBwACnQboS_Sq1jS-d_lVNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINK2kqCXgoqzFXO45xDRU7h5S9fLW0AAIcBwACnQboS51SBg3x7u2INgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINLWkqCY7QC-RH6P0FTtMSsplECqyTAAIdBwACnQboS5n8GjwHBZBoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINLmkqCY4RQyw8ek5ZoYlQf1jQzgbjAAIeBwACnQboS6lwI89W0-_WNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINL2kqCY6sd4nyJAxrV_X7V2xKDpTaAAIgBwACnQboS45Toc8CEQP5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINMGkqCY7OINQ8cg6Az7CHLnwBoizDAAIhBwACnQboS4Sq9Mfel0jgNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINMWkqCY7N264s6u4n3RT6n3n8CF7wAAIiBwACnQboS5AnUGCg3dmtNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINMmkqCY4m2aKDXmijkFQRYmApBNdlAAIkBwACnQboS7pqDZ5sCMjlNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINM2kqCY6p1C-dLRVKHq-OzyyahSPHAAIlBwACnQboS3R7nwgB0O0nNgQ", "type": "audio"},
        {"id": "BQACAgIAAxkBAAINNGkqCY5Qszax_WzxMgkQ4sVBM9JGAALBBgACwGiwS7gu3lcQ7fFmNgQ", "type": "document"},
        {"id": "CQACAgIAAxkBAAINNWkqCY6caEJ3-UJ_OeMKqNGtx-KkAAKiBQACdQ75SyiYXrQ7Esj1NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINNmkqCY6t7ztp4ZLoLkxrsvgEnM9XAAKkBQACdQ75S0EDs8D1rQzQNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINN2kqCY4iQVc8R8bNjwJxtZLUyBGmAAKnBQACdQ75S5uTsl9-MxY-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINOGkqCY5KUsLu-Fu5Yffzv_JGaSkhAAKlBQACdQ75S2ncqLrXdLjANgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINOWkqCY4NSK-U0cjOlDAfS6GXbwSsAAKoBQACdQ75S58kneI1GmkmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINOmkqCY5z1KNdtneKifD0h_qc3MLdAAKpBQACdQ75Sz4fU79WHsiMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINO2kqCY7Jt9nqp8GQEZMYfdBNRZstAAKqBQACdQ75S18TLQZYxOkmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINPGkqCY4faC6BpwKVXr3ojnPvl_1oAAKrBQACdQ75S3257Eh9hiYuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINPWkqCY7JBszYzyCt-yfRTD4zPXGSAAKsBQACdQ75S-X_6WMWaeJDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINPmkqCY7xI95EOxC0aIuTCYrKbFp8AAKtBQACdQ75S_VyTBgWhhAgNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINP2kqCY5_gxr8-O4HiU9BMKQL1DKrAAKuBQACdQ75S8nwaqkrjqXhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINQGkqCY7OlfDHMo_uS3Zx6hEeLOaMAALkBQACGk7QS6p9xG1r__CYNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Cho'lpon - "Kecha va kunduz"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINQmkqChzG6uWBz9OJ-Mn-0OnBzSPDAAMDAAIawlFLI6K3PFdyTR42BA", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINQ2kqChy0Kg-8TW10L7n_w5YkP1-jAAIhBAACM_1QS8jMGJq05ZIINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINRGkqChy-6qdtxjXp9b-9bmAWBcIIAAJhAwACuvVQSx_ezPSX-tqENgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINRWkqChzi9AqExuC9aIVRsF6VNVZ5AAIMAwACGsJRSxzLO6BsISncNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINRmkqChwTG9rXkwghWhfjnYJfD16uAAJjAwACuvVQS6nyXn1xp5GyNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINR2kqChwRvI6aQxftuCg4vz_8UmaaAAJkAwACuvVQS_z5zod58vc1NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINSGkqChxFkxtIGjK-MG1zDK82-YouAAIlBAACM_1QS5IxFbQFQSPKNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINSWkqChwBFcfVstUXl_61XDWMKMYAAyYEAAIz_VBLGK-vCX-P0So2BA", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINSmkqChwtjS4LVRog_dsqQRj3es8oAAInBAACM_1QSyjBYU6jwbznNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINS2kqChxed2jGLzxsCeHWDnyVZU49AAJlAwACuvVQS_acThSo3OKvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINTGkqChzIHdAla76lfF-B-DlspgG8AAIpBAACM_1QS6sY4NWNu6xdNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINTWkqChwFsbZAQqWpeWJMjhGbL7_3AAJmAwACuvVQS3U-EQQxU315NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINTmkqChzctzA0GunuV3vxacW2s2sgAAIqBAACM_1QS0SWesbkEni5NgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''G'afur G'ulom - "Shum bola"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAINVWkqCmDLLRB-rTK8yKTtvDQcT17EAAKMBwAC_kmxSCOzXpWoyXQjNgQ", "type": "document"},
        {"id": "CQACAgIAAxkBAAINVmkqCmAQ8F2KPX3RQMndV8mxX7ftAAJ6BQACrPG5SGbZOSh8CNCONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINV2kqCmBSDulHVdLICZZ3SN1z7e2vAAJ-BQACrPG5SDfDxowCnwRaNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINWGkqCmAdl3vV7pA5f01xSmNvf1PtAAKDBQACrPG5SNjgz5EYjCOeNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINWWkqCmDNeUB7gsrfV3OiKO0KRBhUAAKFBQACrPG5SN8hJM7I28YiNgQ", "type": "audio"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Tog'ay Murod - "Yulduzlar mangu yonadi"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINXGkqCpYDvuOmMD0hyhRQX7rHjNTuAAKRAgAC-SzYSrgjW0SqvXEfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINXWkqCpYsWxPgw9HEphOxRD9Yy9JcAAKTAgAC-SzYSvzKpv-zCXnpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINXmkqCpa9QZwRuxPuY97wXaYKnxbpAAKUAgAC-SzYSsvGjfvJWKP9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINX2kqCpZthCqEkIWud_Wzq7mnTIrUAAKXAgAC-SzYSpaXYSCE8wABwzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINYGkqCpZFbd6sRxg-2KyfzepY4o59AAKYAgAC-SzYSpsm4knUKLx5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINYWkqCpY6fwG6KCczhinO0pmgQ6n8AAKZAgAC-SzYSklqC6HcM2dZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINYmkqCpYYsVgU7u8p97sCAAFy8ciZEgACmgIAAvks2EqOgCz2G1xqAAE2BA", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINY2kqCpb7x6n2iwixPROemUa24A9qAAKbAgAC-SzYSs5WWaVCYWRvNgQ", "type": "audio"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Tohir Malik - "Alvido bolalik"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINZWkqCvQKg5mvp_rbNgIQPD1OpNCQAAKgBQAC5X55SEpnht3BzaxwNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINZmkqCvSs-2mgceu9ubCxk1zM0NuOAAKMAwACDnR5SCV_QSp9omB9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINZ2kqCvQcgZRhLpufqDHKEToIcrHgAAKkBQAC5X55SCGqiqhJs5qdNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINaGkqCvRl90uKUm_IIJHwbfO_PcHxAAKlBQAC5X55SAop56hc2CBXNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINaWkqCvTJye-G4s_hC725btDZ5II4AAKRAwACDnR5SJvmAy4niB4xNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINamkqCvQamQwcG2naxHKyrsVpfJF4AAKnBQAC5X55SFTDHDm_tE9yNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINa2kqCvSsJ9xxrhp40vwFDJ7GSzuUAAKpBQAC5X55SAf2VNckO4y7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINbGkqCvRpxed8CSVJ3RVwt4faO3TTAAKXAwACDnR5SIKSr8wJAT4WNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINbWkqCvRsoJrtwwABmzM1QsMbpWEp0QACbwMAAg50gUg8UwHVMuQ5MDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINbmkqCvTT-X03srLo3COcP7CuiAuzAAKzBQAC5X55SJcTnhGkGhgBNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''O'tkir Hoshimov - "Dunyoning ishlari"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINcGkqC0sYHnkeMvLKW-P4DBv3RGOzAALaBAAC0iB5Ss3FRUdmifgvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINcWkqC0ui00QztH8WzGl6ka2m9hTEAALYAwACmYZwSlxV7Pz6vZujNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINcmkqC0vMjiV3HtRnYUVIgxLYu8P8AALZBAACH115SqaDcoSgSb4aNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINc2kqC0vthZMzv-4ZOnTVL_fYPvG1AALZAwACmYZwShXy3V_GC0FSNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINdGkqC0tu3Fk2-1cVTHbz4a7MEKWdAALbAwACmYZwSlRn0GflKG0fNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINdWkqC0vtTcW3srWhYcP3jeKkjIm2AALcAwACmYZwSpIIg95yghndNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINdmkqC0v665mhgLuCF8d0BuLceDy7AALbBAACH115SppIIAzP5FtpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINd2kqC0ty_R1LYhUfqJF-A-9uTvU-AALcBAACH115SlnjlctDCtUUNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINeGkqC0toXjFHOnufDsPWwt3QIikXAALeBAACH115Skg7wk-HxpO0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINeWkqC0uwQascfB3OOxbVeQfSD7uFAALdAwACmYZwSv1caBxC8pU8NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINemkqC0utB-IE9TkTqTNHwDT8nysrAALeAwACmYZwSsb9rls11zyxNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINe2kqC0sHqbcgejEF8V98Pq0nnqptAAMFAALuqolKcJ8StaHT_gc2BA", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINfGkqC0vORPv4vbeEPaK1lNV-re24AAKOAwACXa6ISvP-G-hDaOGcNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINfWkqC0t6Vbj0BXTFSF96iv0-y4cNAAKUAwACXa6ISuOifjvJPTsoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINfmkqC0sJWAm1TeolTl58xynxDYmGAAIHBQAC7qqJSlChUQd9GZDNNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINf2kqC0sJevH3HvabGz05ji-p6Y2WAAKvAgACJFyJStmPXladJyyONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINgGkqC0vZvm4zhLRzD1q1yBnJpBt-AAK2AgACJFyJSou9itlYGEWxNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINgWkqC0tax6xw2bjaXP9WePFMxthhAAKVAwACXa6ISh-oI18Bp_LFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINgmkqC0t5mXrDMRPkyRpKnSZ0o7gtAAINBQAC7qqJSu-buKZH3Wm4NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINg2kqC0sDUKHzyUIXJjqGEbw_fykjAAIOBQAC7qqJSsk98Otn1OrrNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINhGkqC0tr-6oVL6vADD0Jrj3NKywEAALEAgACJFyJSsQyp_bQywwvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINhWkqC0uFYKODsEMY1pNMtuEnmDh8AAIxBAACnNeZSgx70Ue6FJlkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINhmkqC0si0ovxxOafztnwa_E_f1hjAALGBAACXa6QSt-rut06Are0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINh2kqC0s9IPwxDyGdf2TQKRNNmlRJAAIyBAACnNeZSmEDuow0s0U7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINiGkqC0uDPtaTgrZe4ZTwH6dNcIZoAAI0BAACnNeZStV2LIP3GCiuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINiWkqC0tgdVTqLPDmadzcnW8ML3DEAALJBAACXa6QSkeDYN7xRoDDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINimkqC0siFQ2Gt_sUuEPZn6sMn5DnAAI3BAACnNeZSk3KO8PeuxlPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINi2kqC0ssfTzZNDiAsceCCacRhdJeAALQBAACXa6QSv--q6c1kdlCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINjGkqC0sJ8AIF9FF1K42uc8QLAXyWAAI4BAACnNeZSk7GLWXJwcuuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINjWkqC0sHe0EpJFgZAsKiaw8PLU_KAAI5BAACnNeZSuDBzt8EUzGxNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINjmkqC0tHW4iST03o0xPdpr2FNnZxAAI6BAACnNeZSvD0qAqf0KWZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINj2kqC0sluCgGp1hY9LTLd7b2oTvZAAI7BAACnNeZSkFk8GfgWsoONgQ", "type": "audio"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='Hikoyalar')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINk2kqC63QU1JzvY31tLzEzvLtovucAALAAgACovKISQgb16M_mcg-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINlGkqC61y5gqQHeCqdKmvCtelfZAcAAKkAwACtGBYSNSJe_mo4ZgDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINlWkqC63Irc5v4pKiWSeTJ9yYSV_BAAI6AQACqpFpS49BPxPcjqBBNgQ", "type": "audio"},
        {"id": "CQACAgQAAxkBAAINl2kqC62531hXjqygMnl95-yMG2MSAALIMQACPR5kB7mdtklS9kCtNgQ", "type": "audio"},
        {"id": "CQACAgQAAxkBAAINmGkqC61zsvNC5uxhVMAtartfh3O2AAKeMQACShpkB4VSK1eDVOErNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINmWkqC61yUux2yRm9yS7HLhhJshi6AAJ8AwACw_hISmBXLTO9sVCPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINmmkqC62C9NchDlCGDBimFvaQmeWSAAIPAgACbPpxS8EnNvFuCg9INgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINm2kqC619mkJS57osTymamKT-vr-2AALFAQACnUn4S9RNogRUl1wiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINnGkqC63-ovryvmbQUmb0mOmBc3mGAAKEAgAC9ihJSM2r9LETLepuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINnWkqC61N9j49j6Jj6JcfbhOyWk0qAAKdAQACDEXASeUCsOWJcdNINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINnmkqC62aXGxio6nZ_dEog9ADmIHyAAKrAgACSrDISbgsTfnXvXXkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINn2kqC61oAAFUBmm1uphNjKu1w9s17gACIgIAAigWcEmDE0AU-wVGjDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINoGkqC61lGi3hY53ncHISkGHMq-9BAAJPAQACiyjwSEF0ibbOBp5NNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINoWkqC60157bazEmSk3vmTPHPqDQpAAK0AgACSfM4SCsFHDkMAq_ZNgQ", "type": "audio"},
        {"id": "CQACAgQAAxkBAAINomkqC61PKQABqXI2x2a9Pl9bxFCwGwACwjEAAvYcZAd6xOG2vaT8UzYE", "type": "audio"},
        {"id": "CQACAgUAAxkBAAINo2kqC63rnVLCzOq1wa7pvbhRwIspAAIzAAMWq0hX9HBo1Shj1Vo2BA", "type": "audio"},
        {"id": "CQACAgUAAxkBAAINpGkqC61C1f3btKXFsURxK8Lt-YXaAAI1AAMWq0hXiClkxu2bgQ42BA", "type": "audio"},
        {"id": "CQACAgUAAxkBAAINpWkqC61GjkIF3WSafOIoLu6l2rDZAAI6AAMWq0hXpFnnsSmjMfM2BA", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINpmkqC61l2eiT_mRuAriUCpgsjgUfAALXAgACthaJSk_A0eb2cvsFNgQ", "type": "audio"},
        {"id": "CQACAgQAAxkBAAINp2kqC60dXlrCoZ3Ynd7Y5elZrLasAAKbMQAC0hdkBxP8zYDvCWZXNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="O'nta negir bolasi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINqWkqDA4trTrg5XAgnoQC4UH3N8IaAAJyBQACtzzASDQO8ifFumkCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINqmkqDA7klgABzC7qMudJDJzP8dIGHwACcwUAArc8wEjtWfb5AxCEKjYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINq2kqDA7o3AVCCy3JRm9f5weXr8S2AAJLBAACT23ASGjyrkaa491mNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINrGkqDA7jaXOR9IwYVlyUjB2TwlgtAAJ0BQACtzzASCoaQLYgamE9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINrWkqDA5U9eKBSIDeqUOFztX-C_kTAAJ3BQACtzzASDcnw4Z6x7-uNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINrmkqDA5TGuwtRZCIZGljBQxEgJwBAAJ4BQACtzzASArgDmjZWfMAATYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINr2kqDA6rbX8Qy-97VWJa4RNpe3PZAAKgAwACGJnBSDGA2lphravyNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINsGkqDA5TAgmDyHUzNljQUgic1sq6AAJ5BQACtzzASBMlMEkTRGGuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINsWkqDA7FEjIF0DRXDWh68Fre2egnAAJ6BQACtzzASDFKTQt1oBTUNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINsmkqDA4XI3VOvl5y4KoYrT92d9sYAAJNBAACT23ASHCCBAriukRhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINs2kqDA4S-v1fu1VlkH_cbEGGAsIjAAJ8BQACtzzASLm5Y6yF9vb7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINtGkqDA6V9m9VTNr7WGiHp4_HaAE8AAIhBAAC8kLISG8qV00cUDpDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINtWkqDA6Oldf5KBNDV1N0OlubfwqTAAIfBAAC8kLISEW9K8Rs-wl_NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINtmkqDA4E3ST_SBuBft4WR_R8E-BTAAL6BAACT23ISE-jsn69yPhMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINt2kqDA6AUQFXv-3Rqyspmc7jGSwTAAIiBAAC8kLISJpzuykR85zjNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINuGkqDA4MiQqNqzvVumyUBMFFYkJHAAIkBAAC8kLISEWwrZXHQuh0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINuWkqDA6SmA3QXoaXGglfDsTnTCeNAAL9BAACT23ISFOPI1M4MKyGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINumkqDA4UbSG5yrCobduYC1SbxqKZAAIgBAAC8kLISIi3bmfiVGd9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINu2kqDA4X8fGlQOwyKRSG6uXmclLqAAL-BAACT23ISCkEyouWNTlONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINvGkqDA5McbeQsEmHM12J4Wb8WwRCAAIlBAAC8kLISGCGwH2lorZnNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINvWkqDA6nT1a-QA6HSJKkQPMeJsakAAL_BAACT23ISNbig0iG15huNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINvmkqDA6CQg3aV41VBlMqR3L6A5QKAAL5BAACT23ISMpt3eo1YvcgNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Dengiz sarguzashtlari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINwGkqDGN--d5Kk3fTUATAEoXnuiBrAAIIBgACuALAS9fbcMqPKEvVNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINwWkqDGMUcjA3DtwCuPL9lskvXLwNAAIJBgACuALAS67nGGSY0CD1NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINwmkqDGNdXbGyqMnmkS1qv3VhYIiGAAIKBgACuALASx9PHrrzErTNNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINw2kqDGPcdNP1vvjaB9coeHcJcpzZAAILBgACuALAS4SYt7Qd-8n7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINxGkqDGO-I1GrwZHyhUSqKB7b-lE9AAIMBgACuALAS7cwZ8eg7DWkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINxWkqDGND9nJ39ldE8zqrucYEoxk6AAINBgACuALAS4ebx47GiNWVNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINxmkqDGN0o0F0rSVHTQfeQjUBrS7tAAIOBgACuALAS-SlXb5rwz6VNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINx2kqDGPRZbDbJlbwK11Qc5CLIMW1AAIPBgACuALAS3DEeopE9cOMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINyGkqDGOHUCr-MUmexILjTeb9Mm0KAAIQBgACuALAS8h5u5XY35xxNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Graf Monte Kristo")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAINymkqDPowvIkewK-25UrJCrmyy0iRAAK_BAACFwgYSzrTGbqFnr11NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINy2kqDPqzWcbihMm9Q7a9Wms17AVZAALABAACFwgYS97ctEaIiYFvNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINzGkqDPqu3HA7vebf8Z-vc_U77tLUAALlBAACGUsgSylj1Oh82ZTJNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINzWkqDPpWDcXhy5PUxHfgFNIwd4dJAALmBAACGUsgS6f4f0KbYEkGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINzmkqDPqHtSmvTZ0kbjmkYYZE4rigAALnBAACGUsgS_2610l5RbMFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAINz2kqDPoOPWudAn10tK7AA9MO1KSxAALBBAACFwgYSzrDG0g9PsN5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN0GkqDPpH9VTCT5tc_6D6vntZbG8mAALCBAACFwgYS-KfO86EDtuhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN0WkqDPplErHBiRhNzAdiS4XAaY76AALDBAACFwgYS1KS5RkXbOXfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN0mkqDPrphtWPAcEmcSPavtoJ8x4JAALEBAACFwgYS_Cs9gls2JM0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN02kqDPoXyFkt_bYRzFcOzp5d_B4jAALFBAACFwgYS8lcFYSyVKWZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN1GkqDPprqcg_mRH8Qgta0u-8_1OHAAImBQACFwgoSznTsUlHFJ-INgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN1WkqDPrkx_rZ-id2OhOcz6wsi2RPAAInBQACFwgoSwXWdvymmy9ONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN1mkqDPrDjCEE_s-7AS2dESS1N3pqAALDBAACGUsoS8RXDrnO6KmDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN12kqDPpMZ_745NR26z5wvYUIazOnAAL6AwACGmcoS6y_t5pV7RGdNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN2GkqDPpaIyCvlJoCD79orJDWd5FaAALEBAACGUsoS1Bg9rnU7pKBNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN2WkqDPrJsu3Z9Hhm8lyyRcgK6JxgAAL8AwACGmcoS3A2zsLrXxWGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN2mkqDPqh3mmjCFBRFZPh4_GEh_veAAL9AwACGmcoS1012jPzZwk-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN22kqDPqyfbrb4reoIWKB84Rgjqv8AALFBAACGUsoS3zgqi1dd1AZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN3GkqDPrK4L69r0qeoj_grzLKJQ4qAAIZBAACGmcoSzzIHnkamXmDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN3WkqDPqtw2fV2muBjGQGoiRmjQ-XAALUBAACGUsoS8MV9MmkhFQiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN3mkqDPqrBfCTXqLgdXWtelpGOfmzAAIUBQACGmcwSydIg8kWpgG0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN32kqDPqpb3jQffciCEuk589coRZNAAJ4BQAC1fgwS8utw2ElE-VwNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN4GkqDPpRRQABOV1XmUGuHT_EGn-3bAACFQUAAhpnMEvC-DlScN1bcTYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN4WkqDPo8Hr-175NawF_BwuTQ8vyGAAIWBQACGmcwS_C4xgABwoCv9jYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN4mkqDPq327OrOopC-i4Jn_0v9ggJAAIXBQACGmcwSz2zCDyBE3NLNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN42kqDPqUupPTFD9SXH1xAAGG4sGtDQACeQUAAtX4MEuvmXznMWmyjTYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN5GkqDPrZYdywRRO8ZgABrylX_y-jzAACGAUAAhpnMEv52UbmxM4nBDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN5WkqDPqbxFJbZDu0P2oGett9BwcvAAIZBQACGmcwS-EwbJuGnb_BNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN5mkqDPqUhYj1gTNRqIEQuqn-dYShAAIbBQACGmcwS_7Q7abFzctNNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN52kqDPqvg3YiblUiGRVXNn-WsTaqAAJ6BQAC1fgwS8WmaETufMe-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN6GkqDPr5mh4IeiMIGS4ycKGZrnvNAALUBAACK_tAS-I19satO3q-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN6WkqDPqw3QKfdGYmVu2Rf2oKf2jiAALVBAACK_tAS0VR-2eCTSFsNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN6mkqDPoPmcJW_NyoyA6uiIPrUr_nAALQBQAC1fg4S0Hztw0RCdQ6NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN62kqDPq3V11-6l2-QEie3umPwlTeAALRBQAC1fg4S7Ccc_14eYnGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN7GkqDPr6IAMD19wQ_t6SfnfU6jjGAALWBAACK_tAS5tzlOB-Sy-6NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN7WkqDPpoTFSOoOxxxq3mc1hBormJAALXBAACK_tAS2lIlgkzxY5FNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN7mkqDPpb4q5UkQABrt6pOLOJQPc98wAC2AQAAiv7QEvDHNJYH17MdDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN72kqDPpUM6mbCth0FMJJAAHAkG8axwAC2QQAAiv7QEtw6L1Au5wjOzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN8GkqDPq9id0vNHdMzjwwSpdP651eAALaBAACK_tAS0l2w0ZQ9Vs-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN8WkqDPoJolb81OjagA3XjpTS0n5PAALbBAACK_tAS1ANmQnJqGsoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN82kqDRoxzVdU5rwqnHkQLyrJrHXsAAJbBAACUjFAS32a6kFLrNMNNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN9GkqDRqgrwKf9rBVKJMCn9LAFryRAAJcBAACUjFAS_njPUY-MecDNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN9WkqDRrN9VOXybX7YNe9PWasPzz7AAKhBAACK_tISwg8mhywca5ANgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN9mkqDRrlHVIJOG-iY4I4DGlQuyXtAAJdBAACUjFAS0W5oAQHK658NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN92kqDRqbJtWDCK9BMO5BNKCD7aQ7AAJeBAACUjFAS8183dk_h0PTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN-GkqDRobaaCK0Yr2x81Ypmyb-UXkAAKiBAACK_tIS5ddxuEGSA6ZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN-WkqDRofPtymk0CVTsD_UOzEAsKIAAKjBAACK_tISzRdchf0pWT7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN-mkqDRqEYltz-gtr8m7wFED7DxrXAAJfBAACUjFAS0MT7meyojTgNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN-2kqDRpj4EL-PK4VLdin2AmE3B_2AAJgBAACUjFAS-UaMGuwAAHYJzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN_GkqDRpvFugR2sk8kQr287Tq5ikUAAL1AwACS4FRS9_BGZObE3KVNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN_WkqDRqTWWNjCuGvoftBYvlLvfoZAAL4AwACsBRQSwYTq9gP7nezNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN_mkqDRrX1eeDLjzdmf0eTBlkSqROAAL5AwACsBRQS4yjSbczGoxpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIN_2kqDRodKs1kHrd3MMbC2YROOSoLAAL2AwACS4FRS1ZPcNWPR5BbNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOAAFpKg0aYWNLNp5YtlYC7_Qcn8TuhAAC9wMAAkuBUUsp6wnuGP7V2TYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOAWkqDRpcrJyvUnhRgMVDs4s-YGmsAAL4AwACS4FRS9h0YRahCCPKNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOAmkqDRolDcqQoLMBBYkDq4gpg8ARAAL6AwACsBRQS80wQCRmI5Q4NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOA2kqDRr0Vd-mhvHaD0Guz6Sp1eEYAAL7AwACsBRQS4lo-5kSCG9rNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOBGkqDRr6U9_BGErjnRp7kMEhT-BCAAJhBAACUjFAS-Z3EUj3q5huNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOBWkqDRpYZlMTE2Qv1EFlxwlsgk1zAAL5AwACS4FRSzep06-nMzhTNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOBmkqDRqwKv1NAAFTu9UI5SI3B6fcbAAC_AMAArAUUEt0xdl2Ezsp5zYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOB2kqDRp1ihVtPx0FzunfkfayNU40AAIgBQACYcpZS3fbD2ojXTeFNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOCGkqDRoHNx6LsW0viyLdDsIChsWxAAIhBQACYcpZS7gF_kETHVzZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOCWkqDRrgjUf3vsLH408525KRqaUOAAKUBQACsBRYS9_KV0A13B7fNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOCmkqDRqTIV4XUaQ-T1hJJ6KG9RuqAAIiBQACYcpZSxGJm_owEboPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOC2kqDRp8ISeZ-0iI1bGIBfw4CeQtAAIjBQACYcpZSxDTvLeVcxNpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIODGkqDRrIv0n-ogABiOOiAt8xEKW7ywACJAUAAmHKWUvLkJP6yXOT-DYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIODWkqDRpbuXLComAgOe5p50l1h4VqAAJAAwACYcppS-F3Fu_xbtNKNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIODmkqDRoLx_-VsPRGJ_0nJys-WwauAAKvBAACkHhoSxGMwBHno61gNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOD2kqDRoaEwAB5DL0LslVdpJgzkK04gACQwMAAmHKaUsIBJPKQZWgtzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOEGkqDRrQvl9xjhGjKDTuXyW5mtfnAAJGAwACYcppS8r_H-T5VEBYNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOEWkqDRqrIBz36YyMpWeie-tmK033AAJHAwACYcppS35VYKXWlTQJNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOEmkqDRq9NVpqswTk-bgDjnLBe1LkAAKwBAACkHhoS3J0PWMbgxA9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOE2kqDRr049tajTCG9jqE7zjDT57uAAKxBAACkHhoS30E_Ci--W2zNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOFGkqDRqx233Iyik7x2pE46h3GaQmAAKyBAACkHhoS1id9M5S491ONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOFWkqDRpP6B0ZX2xqK60AAezliuPwqQACSQMAAmHKaUsepaTANmsIgjYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOFmkqDRrSOdlPsxNBMWFeLARZ950XAAK0BAACkHhoS1pg6aq3KZwkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOF2kqDRoS4z5ZwFm2XXWr_Gc6pEbLAAJjBAACHm5xS2NZbk9TUcmeNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOGGkqDRpf1i5RjXFLDYTgjXpIrWn3AAJkBAACHm5xS0T3pGyZx-wbNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOGWkqDRo6ASPBPJAnbu5-131VDAZUAAKeBAACBJZwSxm5o-lC6cKeNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOGmkqDRo9s-qMkFvJLlvcmN-hrkRfAAJlBAACHm5xSyf20-eiqW6uNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOHGkqDXfraetPK9q8f--xAzEWaOmmAAJmBAACHm5xS8mxXG1KZIRhNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOHWkqDXc9gTbU4WTcCTagqpXyMFzhAAJnBAACHm5xS33aj8dVL4VMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOHmkqDXdtCaDTe57KyepvjA7Y8DhIAAJoBAACHm5xS6FqrTx-SeuHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOH2kqDXdMXrBzXQO0h5q_ZY9Y5JkNAAKfBAACBJZwS7wqzwOQjrSzNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOIGkqDXcnO3yFkmi0u-Q37_xiOviEAAJpBAACHm5xS1s1Dwf5-Rw9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOIWkqDXcWr5OUWTHKdGV4cEBELbuYAAJqBAACHm5xSx0gIsMLQ8xfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOImkqDXesqUZKkOQ_9UvuCcYidfeZAAKABAACTXN4S5BVnwGcwHX3NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOI2kqDXc7Y58U78ulZJUCc2NqgYQEAAKBBAACTXN4SyQaoPBY4KhmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOJGkqDXf_m3jk2eAZ0dxuOqH_6Zx0AAIuBQACNc14S1C-A9pvbOEINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOJWkqDXdwSflyCIc72D2L0-d3uJGuAAJfBgACBJZ4S8rTTcHmi11wNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOJmkqDXdAXWjVlEv2D9sEK0ToUDaIAAIvBQACNc14S7r3wzjW6H9_NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOJ2kqDXe1ihndxd_0yKi18Dt71doYAAJgBgACBJZ4SzAdjYgCrZYPNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOKGkqDXczjoURM_prq5vNZHXODuP_AAIwBQACNc14Syaf_JwOtwu7NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOKWkqDXeil6HFByApcw2oxc2A6tbEAAIxBQACNc14S8AgXdhQ6KizNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOKmkqDXfnz_FBRNGk1Mzd6ufDdi7LAAJhBgACBJZ4Sxs4ss4B34cMNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOK2kqDXcKhDG--JCAPYkRqQdoxLQ3AAJiBgACBJZ4S3jf1UMoS4z2NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOLGkqDXdsmHEBkOakpziSzfvff4oBAAIyBQACNc14SyEkcIhamnElNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOLWkqDXcrV3V8bDrEtk1uQoVBYy1_AAL5BQAC8fGBS4-wQbKnNWdoNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOLmkqDXdwGGxdb8SyoUhrVBmNhwRJAALFBAACTXOAS3PgQ0Wjg4g9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOL2kqDXeEsC8aEZ5cI0Pyv1ldFJxtAAJZBQACNc2AS8Sv5U4-CZQ9NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOMGkqDXcbnzgLxItK29sDnEtdj_2GAAJaBQACNc2AS2SFjE3YN2eRNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOMWkqDXcFkA4L0E5-GGp3-WZCIbs1AAL6BQAC8fGBSyqiaBj56a0GNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOMmkqDXeLKUbBQQk0_9g7MF1iCqs2AAJbBQACNc2AS0ZPLD9tJONjNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOM2kqDXfDGswLx-wvQcOcbguyBDTiAAL7BQAC8fGBSwRmAAFF18QMGDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIONGkqDXcBf66kBDYatLFbKgfVru7PAAJcBQACNc2AS9moszlQ1gYGNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIONWkqDXeqkPJfRD0WM0USZT4mmGXyAAL8BQAC8fGBS8rgtlbrpEMSNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIONmkqDXfkOsIhTqLUtM-8dYS03U6sAAJdBQACNc2ASzBtGWRuws4qNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAION2kqDXcsOrPUDFpPM-jewGsjnCjyAAJeBQACNc2AS_yv1uiNNvNZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOOGkqDXeIocck0PKCcW6t39omijDqAALmBAACVs6QS-mV7yjgz64INgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOOWkqDXdB6d07SPvGRNuOYHSkt-VTAAJLBQAC-E-JS-eEammYc-HuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOOmkqDXe_QpyBaFhmmdIYIGDEJdpVAAJMBQAC-E-JS1YyWijMwyEkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOO2kqDXfJeaJ7f7WYteoapTTZjTZ8AALFBQAC8mqIS_Rx1_vtGgGUNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOPGkqDXeAblwLuhkv_xkf-r9QhejaAALGBQAC8mqISyVbFzj58HyqNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOPWkqDXc-Z0RyArr-VeMU3MEtlJ6GAALHBQAC8mqIS-CpozRcaJFmNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOPmkqDXdGUk5spcFzuai9OgKn_WLgAALnBAACVs6QS9P2fcEYo3miNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOP2kqDXePUQc9ZRlkFKS2QavudJtvAALIBQAC8mqISziXaUipAk-vNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOQGkqDXft7aX7xcT746poiZa5q9TIAALJBQAC8mqIS5xjk6ByC_RCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOQWkqDXeiHBaLkzb0DKks1WMk5aWiAALKBQAC8mqIS8ZdEbhk3ZXONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOQmkqDXdDdNlXHH1-0e2p6eghd8nZAALLBQAC8mqISwiiivUvWFIONgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOQ2kqDXdbA0avuS9Iw--yHfcvEEwdAAIxBAAC_PqYS_jHb9ID-3kHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIORWkqDYvXMfYRsTmZYLVqosbCwOG2AAIyBAAC_PqYSwmFHhzmhzBINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIORmkqDYsONLBZSV7xQgSL4WCjXpYqAAIzBAAC_PqYS-bKtGDJQd9gNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOR2kqDYu-p0FXicLxfoLBkuN-Y97MAAI1BAAC_PqYS4VFaPKhOkNfNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOSGkqDYsX8EPDUE0xXwsBGcrlTbiWAAI2BAAC_PqYS0Rg5t8_VqwwNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOSWkqDYuWsVX3T8lKf-x59BYO-7CEAAK7BAACpVKRS7SLCQxOMO9XNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOSmkqDYsVGjkD0r6fgrqTDnxg9AzlAAI3BAAC_PqYSyD00ukFy1j3NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOS2kqDYu4GyQK4KUvpSyqmBVMMdH8AAI4BAAC_PqYS2l8ox5-ElFZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOTGkqDYuLPeKEv1Lk8hd9WtaEk_Y7AAK9BAACpVKRS2mWManHJJM8NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOTWkqDYulf2lDNwLYC9lU8lqLdCFTAAI5BAAC_PqYS0MaslSTxGgHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOTmkqDYv3fUIVYliSmudQZy-ZkEAvAAK_BAACpVKRSwAB0mEnPmnW4zYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOT2kqDYvO8QtKbhkBQBKDFUK31CHxAAL1AwACu6CQS648XSmN-mylNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOUGkqDYuXK1mqmxC7LtN2a52IQhkRAALABAACpVKRS5sPkfXCh5QpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOUWkqDYtZDBKbaXBlcLhw90kCxD57AAI6BAAC_PqYS0VZY05OsjhINgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOUmkqDYsMtEbsU3RVBfXOr3ueHArjAAI7BAAC_PqYS2V-shOgQBcJNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOU2kqDYur8Y99J126aRO-FG1jP1nCAAI8BAAC_PqYSwZjyxfdGdMfNgQ", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="O'gay ona")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIOVWkqDkm9OH9JUEf9e4d5lPdPY7p2AAJYAwACL4agSjGE9G1NZ__5NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOVmkqDkngD-ZB1P9E2hIoAQKRpkxtAAJKBgACryagSqAO0Q9Q8Gc4NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOV2kqDknctQ4fJFpSTnd4r4ZdjlEJAAIrBQACauGhSsY_7mBDN4rkNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOWGkqDkkkjHB6H4cX1asxEFGs17xCAAJvBgACryagSkRMCN8emhM2NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOWWkqDkmTLnhBHn5flUVRMQFxUA56AAIkBQACd6ygSvlKgtbG_p8xNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOWmkqDkl58RGqLSFrjasXxcAkhbzcAAJ_BgACryagSu63KWtO0CaBNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOW2kqDkk37EiOK8-aJH7QXyBe4p_UAAIpBQACd6ygSlgn0ZKz3Kl2NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOXGkqDknxtbs339RxMEANnXxS6pnrAAIuBQACd6ygSo6GlPMNqPebNgQ", "type": "audio"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Chingiz Aytmatov - "Jamila"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIOXmkqDo8bnln7J42D02yHWzIWdD5pAAL3AwACRg3hSefna8sX11SuNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOX2kqDo9xcotAykqZICZbBzJE3zBIAAKNAgAC0lfhSQNxsbr2TJ_vNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOYGkqDo91TiH5_Ic5jnkRzJU_oyuXAAL4AwACRg3hSWdZKPviEgitNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOYWkqDo-oIkBMpRW7B_HjdTAkXEc8AAL5AwACRg3hScd4MjlUZtvWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOYmkqDo_zOnxaTc4rLiVHwZdY_wE8AAL6AwACRg3hSWkljYKDqWQlNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOY2kqDo-Ay2cKOtwDSBdzPa2WwnpUAAL7AwACRg3hScTGRht6ceiiNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOZGkqDo_5d4wY8TjZZ8eEBZVkbirhAAKPAgAC0lfhSeVJAbgGvfx1NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOZWkqDo-zkMi78hxskg39XY43KWJBAAKQAgAC0lfhSV723PWfuxxANgQ", "type": "audio"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Paulo Koelo - "Alkimyogar"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIOZ2kqDscZbV0NvZ3fPDUCVW2Hvb6HAAK_AgAC9ftoSLU5AAEoEIctMDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOaGkqDsdfaGnt5bimQCzZaZwLrgABGgACVQMAAsHscEglXDj5iCvr5TYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOaWkqDsdn7B2yfr9X0_BWrAI-L-7xAAJZAwACwexwSEDGXghqx4d3NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOamkqDsfwMFGj1sZs54sXAXzOFjhQAAJgAwACwexwSECL9c8xw6gWNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOa2kqDseHdlG-GML4lkM8IiaF78nlAAJmAwACwexwSPDrCbi-2UU-NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIObGkqDscaX1aNB9hDJ_cXMIyz97vBAAJnAwACwexwSJFLJXK6SLowNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIObWkqDsfcDPMPs4hwFt7veefteYa8AAJoAwACwexwSOouBHL556QBNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIObmkqDscEDpN618HOeQ_xaU4lAvNxAAJpAwACwexwSDYR94zxrIbRNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOb2kqDseNZHs24R--zL8y1u_o3yUiAAKoAwACn1JxSH1-oxxeSgu6NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOcGkqDscQutw7cjIGBor1cDofY-QAA2oDAALB7HBI6mkuufq6brE2BA", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='''Chingiz Aytmatov - "Chingizxonning oq buluti"''')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIOcmkqDxOIR4fxxcjMiyxw53kAAQrFlAAC5QUAAmfAmEpZHti7PgOUVzYE", "type": "audio"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🌐 Hikoyalar")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "CQACAgIAAxkBAAIOdGkqD1d-mhwzA4UoyGN7yb2GvZK8AAIRAgACLXoYSFKHPcE_O_X0NgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOdWkqD1f9mHjUCS1b7HsMMeIKfZgrAAKeAgAChMgAAUn4AUBVONm0EzYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOdmkqD1d5k7WTvxTT6aEgV-dGsGExAAK1AgACSfMoSCrdo_iHUKLtNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOd2kqD1cGN1ZDFOPK8J2U8Tr2ht28AAIlAwACvyMQSB1pDy0ub9oCNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOeGkqD1e9JhppLPLCZUyKLwYJ6F4oAAKTAgAC7FxoSIB5EovduhWHNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOeWkqD1dhuE3cmBlXTTSOobEGCmozAAIYAwACLogRSgABwgnCxH0DXDYE", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOemkqD1eJz1eaBtgcbri_ZKa97s8dAAKOAgAC6o2wStgJt3JOWsfpNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOe2kqD1ehPgSCgDyLHvXOP9EKsOlpAAJAAQACBTNIS16WUhxO8TvZNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOfGkqD1exB2bZfJ-Qp9xdDaBs5PaTAALrAwACLN8YSrQomCoVpH1wNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOfWkqD1dELJHPUYjUN3gw4SDIoLF_AAJLAgACjldQSCGJkDzmqZdjNgQ", "type": "audio"},
        {"id": "CQACAgIAAxkBAAIOfmkqD1cBUEkgS75Xkhyp9GKm1v86AAJNAgACJfgZSrU2vXs1z7QnNgQ", "type": "audio"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🔙Orqaga")
async def answer(message: types.Message):
    text="Sizga o'zbek adabiyotidan audio kitoblar kerakmi yoki jahon adabiyotidanmi? Tanlang! 👇"
    await message.answer(text,reply_markup=Audio_kitoblar)
@dp.message_handler(text="🔙Orqaga")
async def answer(message: types.Message):
    text="Sizga o'zbek adabiyotidan audio kitoblar kerakmi yoki jahon adabiyotidanmi? Tanlang! 👇"
    await message.answer(text,reply_markup=Audio_kitoblar)
@dp.message_handler(text="📓 Boburnoma")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICfGkmxTaXJFcOZx8kJlpdcrCMvxPvAALsAQACk0vwSBTQlnEPTCbRNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICfWkmxTbycTopX4zymISK9QABAyTHnwACCgUAAgWWSEpy4j08y0ltWTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAICfmkmxTZy8W6VHmCkoPEJOfCVOS4oAALrAQACVXmRSLAxKwQFBnudNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICf2kmxTYVGX2Z0GaIAAEk37uDxb_GQwADBgACbFIISDJSnXK100gbNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📓 Shohnoma")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICgWkmxWi293LhAAGSmtSMQvl1BSf4ngACEgMAAgLduUoN-lmY_tMdODYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📓 Zarbulmasal")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAICg2kmxc6y2fPS7IaME8QWwymqotBqAAJHAAN-UnlQFa7T-nAU_o42BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📓 To'rt ulus tarixi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIChWkmxg8q5219RAwdSLkG5gaWO7UeAAKcBAACp61ASY1qwL6b8RRHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIChmkmxg9LueUmGDIV4u5xjQtdhFcxAAKOAwAC9QYZS0xuFuMAATYLBjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAICh2kmxg9w28Vgv5KxiLlTearRbwc-AAI8AQACfOehSuXY6g0yKm0wNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📓 Devoni lug'otut turk")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICiWkmxmKSoNqVjaAeg11rV5l_C-Z0AAKkAQAC-FDxSQ2RKmoLKBBJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICimkmxmKnPtwny8Mp2JWzO-a2G6SUAAI3AQACXzOqDiquay-dJ4nkNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICi2kmxmIfQATTh_rjVveSg9UHML1mAAI4AQACXzOqDnqoTK-UIze-NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📓 Qutadg'u bilig")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAICjWkmxrFD95qjakUaoArfEfUVke1IAAL1AQACcy4YStUwBycr2uuiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICjmkmxrFa5eiA6SH7OGJTjQSSr83sAAJHAwACRu0pSlJHRtz2DjJZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAICj2kmxrEjCbzDhnE1G54uWwSNv3UiAAL_BAACZPUpSl_LQLk5BCJ0NgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text='💯 Top 100 kitoblar')
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDTmkmyL9pPfl42C5st07KQvPNSc-BAALfAgACb4_QSB8Cu3VNAAFQrTYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Tafsiri Hilol")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgUAAxkBAAIDUGkmyTCGnfdO18VfXygVpPbJyaKcAAJHAQAC60eAVLyffDhln6iLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIDUWkmyTCYLNqezaf0V37hKj6_A-vDAALQAwACtAogSzFsjHdnnf4dNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIDUmkmyTAsQu-ISpeRkUl6CK4neJsBAAK1AANNvlhJgrqSNsDOvk42BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIDU2kmyTDELbF8NLH7RhjghM5WNvImAALRAwACtAogSyNcWvazAqW7NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIDVGkmyTBYN9HerdKTODjndgzo0TeCAALTAwACtAogS6-qoJ3j21EfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIDVWkmyTC4t3R62v4BqkmNOnNVJDtaAAJeBAACCpAhS-8TPSqHNu7LNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIDVmkmyTCu0AQlAAHnMb1HMmvMHN9jkQAC1AMAArQKIEt2mJTdgjyzbTYE", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Jannat vasfi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDWmkmyasoyZetiUTP9xILiKHdEInXAALJBAACTWYwSJ3CbC_6Au1sNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Keng rizq va baraka omillari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDXGkmylVDySB94Nuwc25_Nas-drg6AAJnAwACqAfwSM41A_4waibmNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Istig'forning 40 xosiyati | Salovotlar")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIDXmkmyyDBR5GoLRhsyS1o5B7vsvM3AAJyCQACdtd5UEMBPvBEXujCNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Qur'on - qalblar shifosi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDYGkmy1O2cm9PMKOdSt-JxT18KkAuAAJZAQACWs0pSD5ps95S8YcbNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Baxtli hayot sari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDYmkmy2L2HBJNszeFnOHK3fhZDyoFAAJIAgACpPxQSC6dbcJQ14RSNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Payg'ambar uyida bir kun")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDZGkmy22FU97cA_SS9Bi8QRy99PLOAALRBgAC5Jm4SBxR7ydWRGvgNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Shamoili Muhammadiy")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDZmkmy3mkQm91QvME6ksZ-hcP-fgAA7oCAAKBD2FLq0SAIDku6DQ2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Abu Bakr Siddiq")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDaGkmy4Z2tS8IU-MGMyCVR9-CUG4wAAKRBgACpQAB8UiUhsmNFmNG4zYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Sunani Termiziy")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDamkmy5LBtzalJWopzb6CGo1E7efQAAJeBgACYg4AAUixmZltu0x1JjYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Hazrati Umar ibn Xattob")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDbGkmy5tioN-RNnWmofAsfLMa4d5iAAJxAgAC-wfgSf92PCKOOeKENgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Musnad")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIDbmkmy6bgF0Xn-sf4KEr1qgGALYwZAALzDQACeE0kCLKsqFXfDAGkNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Mukoshafat-ul qulub")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAIDcGkmy7BTo2Dr7g_MH7RCdI6Ft28UAAKJAAPB7KlHA1OJfC6CX-82BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Ramazon va taqvo")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIDcmkmy7pXUybwzIGgGPL6lrAL0UpfAALUBAAC0bwhSQc0L8SL_d_kNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 1-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIEqWkpKDy7QLkTsL7CQTimIoxkQy7lAALCCgACa75gUNy_g87z5GLLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEqmkpKDx1hpMTWa1HryS8Q4XKKX1KAAIRCQACPJN5SNh32lIc_YJoNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEq2kpKDzPvk6Ol0sZR69CGN4jvz84AAIXCQACPJN5SFwJns6ruk_wNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIErGkpKDzgUVX4hQw3Hddnd9TVtBbhAAIWCQACPJN5SDsSC3eBb6zgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIErWkpKDz-RVCYY7A8vq8VOXyMk99ZAAKzCAACPJN5SPIh-Xn-fiB8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIErmkpKDx1g6NJRlFbzHjSznI23EI6AAIVCQACPJN5SICUI6UToq-TNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEr2kpKDzrWidu47Grrqhx0YAe6kM6AAMJAAI8k3lI6CtajNHpGHM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEsGkpKDxHAgr96L21Z5oWpqOgMVfWAALaCAACPJN5SNV8JUuhgkbpNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEsWkpKDxQmBMmNxxs1_hq1FS1Wl8kAAITCQACPJN5SBC92SXpDOf-NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEsmkpKDxu7jOT-_zeS6tbD4YyexexAAIJCQACPJN5SJiJoRe7FV_6NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEs2kpKDwWE8uyzjgy28Xll7gLmKBZAAIKCQACPJN5SC7VJ3LtgIdNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEtGkpKDxM5fVmmHhNcedVm_PgaTd9AAILCQACPJN5SFChH8SxB8MYNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEtWkpKDx4Zk3-TA0TfFzNEICxtX4-AAIZCQACPJN5SBKHno5E1YLzNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEtmkpKDyYO06u5lL9U6BWxS4d00hmAAIHCQACPJN5SNBhbsoakqoTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEt2kpKDw9GXlVDWrTNcPTsSgvoiakAAIFCQACPJN5SO9LFoua-wUcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEuGkpKDzP_EPmmCaQsP9Gi7kxVaNTAAKaAgACWJX5SlbjQsg_T7i4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEuWkpKDwAAZxWQtuJDHp-6eL06fsyiwACzQgAAjyTeUglkR-9ZL1mJzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEumkpKDzqkCsD__oO1IniKkYzp_LBAAIICQACPJN5SPa3QfQShQs_NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 2-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEvGkpKNhAgFYynJmw9F1lEmOoT6D6AAJSCQACPJN5SGuPK5H2a89hNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEvWkpKNilzhZb9aQXBOsFbzXEZctVAAJgCQACPJN5SAL4MvWejVo3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEvmkpKNhU7LYHi3S96mAdqRpUmCbkAAJlCQACPJN5SKQH1RCnqeIAATYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEv2kpKNh-MLbTGGQbln2_VFfWlmBZAAJjCQACPJN5SPzgofIk1h2kNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEwGkpKNj3_o6PbHNlXE52WL4U7dQFAAJnCQACPJN5SIaiJKGTs-fJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEwWkpKNjzA22WCt5H9vIH4-ZhYM_iAAJoCQACPJN5SJBnMRodmoByNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEwmkpKNjpQ40fyDezoeCv4EZsGHUvAAJqCQACPJN5SIk9grdovOc_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEw2kpKNh2-e7-SxegqUUZp6YHVjE8AAJtCQACPJN5SFxSu8_E-RWBNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIExGkpKNi-Zgr5JpdocznkCZe7jXIBAAJuCQACPJN5SCtpnzoz-92aNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIExWkpKNgmQ6ibOiZDJO3OrlN7qbcnAAJwCQACPJN5SGf4AAEhPFrFPTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIExmkpKNh-TGNAW5uk-ZDbeMJEWgRxAAJxCQACPJN5SIbxHB6avwerNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEx2kpKNj0bnKLogABIDbZtnN8qMP5nwACdgkAAjyTeUhqY9bQ4AL4KzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEyGkpKNg_pt_QS9297g_ELJsqv_78AAJ5CQACPJN5SGH-Sd64Fk7MNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEyWkpKNj84bXUAAGuryFfFibwurdSIQACfgkAAjyTeUhkIZW0O0BBSjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEymkpKNgIOVorOivLEbuwCgPRNpRgAAJ_CQACPJN5SCN25MZKz6aBNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEy2kpKNjrF0jtRzoetY6QU-YvRJ6aAAKyAwACYwXgSO4s6f-8yde8NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 3-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEzWkpKUwhjG5XZNK-Fo6-_it_2PSBAAKxCQACPJN5SE90PGqw1ImbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEzmkpKUy-l6KhbR8KG8OV8vr6Lm4pAAIzCgACPJN5SCwX3YlbOkvtNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEz2kpKUzxQ2Rw_2I0xzoXzvpr3ATSAAKvCQACPJN5SHtNLHyUIegvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE0GkpKUwMTH8LzMKfhCo-yxKPsq8jAAKwCQACPJN5SL-Zbh6kC6ssNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE0WkpKUyNNPNjBiNCIxtp8pwC8EbJAALICQACPJN5SMIsv76r0CDbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE0mkpKUwlJauIETVQgSeJUtL9pylWAAL2CQACPJN5SCWZBM7iuge5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE02kpKUwyV3vzATDw9XI8iKPH_hYRAAL-CQACPJN5SJdIh8waLx86NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE1GkpKUw1KZxjYGOZj47HHa62cnM2AALvCQACPJN5SL4cL_r9YkJgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE1WkpKUxUihp3fw6f4eUZzpj1ndtEAAI1CgACPJN5SCDUJue3DQ-wNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE1mkpKUw1aW0lrOYYvCkpbbGukw2iAAIFCgACPJN5SBQDQpn67mSoNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE12kpKUxTp_6sdBzuD34PqFF6XeoNAAIBCgACPJN5SKn_VwvonbAGNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE2GkpKUxHXnqy5RmGKQLlM3Xirw58AAIJCgACPJN5SNKplMls3W3LNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE2WkpKUxyWV2G_UK0W5VjqtbYqKa6AAIHCgACPJN5SGrEwU6JEZvVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE2mkpKUxsZewTV6ArRRoQwDCVSI0yAAIKCgACPJN5SJwWDfjwPGyQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE22kpKUwhWeEGiEacjv1_tW6azGr3AAIQCgACPJN5SEkI24Xx8V4BNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE3GkpKUzoBDSIF92vslHR92Ry5O2MAAIRCgACPJN5SDENylPglRPkNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE3WkpKUySN5FQIJeDvdiS0hm6kl30AAIXCgACPJN5SL0u6AFzsG1rNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE3mkpKUy0rp-5gq3Pt0sxgOfUkGghAAIVCgACPJN5SKe-W_yjLO34NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE32kpKUxS54jKfVhJG7nijYV6E22IAAIeCgACPJN5SJ-kfqqvLdK9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE4GkpKUweypZIrsfozz1ZpE1kuVDgAAIfCgACPJN5SHxgPo6zW1mxNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 4-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIE4mkpKdknt39ksQZp8Rvp7TE6hdbvAAI5CgACPJN5SOI9bp4NagbjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE42kpKdlI0hYBeJmmgyGC95Df7xn6AAI6CgACPJN5SGNWc4XpG4p9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE5GkpKdkBwib70s1Acjf79kgbRwb3AAI-CgACPJN5SL39MktoouFNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE5WkpKdmDg6-cO6YjNIM3A0nEh9w-AAJgBQACbuKASHXXH2mkm5H_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE5mkpKdmdt0zMGJnXPUQqeIc4jdmyAAJhBQACbuKASNMIvqlD4n6ENgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE52kpKdn7H-0fIjmkBuVx7NgVK64uAAJiBQACbuKASEqv-hJr3c-3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE6GkpKdnkQXJ9uXBbFfkC7FC6DmurAAJqBQACbuKASNm6XjDMZKIZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE6WkpKdl5LTaxQhYMHr_AfVU7vLyWAAJtBQACbuKASKsflqxNJ78yNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE6mkpKdnt6I26smba2Qjkc0UvsSgeAAJnBQACbuKASIro32W9N0PwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE62kpKdlIIZmNUf6VhRXQLmYMQ3uGAAJmBQACbuKASFTHH-To1XjMNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE7GkpKdlclE66ItsFB1KvURkF2KMkAAJpBQACbuKASHRey2kvowwuNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE7WkpKdmfnDH8-sp1sYH5pFBIHAs9AAJrBQACbuKASMP2N7k-FhnyNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE7mkpKdluPl-eO1B3Wz4xf8o9kL-WAAJjBQACbuKASJ9tRjC6_zSfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE72kpKdlXYGOSydOQnvurQkAGFkbeAAJlBQACbuKASDvscJ3Zyu8lNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE8GkpKdl5HQHTQ524juRWrL1uEnxEAAJoBQACbuKASFr_NeqR7Nw4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE8WkpKdnEAZ4P6toJAoGU5Uv3pAqqAAJuBQACbuKASDxs_Wa_ZY49NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE8mkpKdkbiuFJtvew928EJKcmx32RAAJsBQACbuKASF7TzokCDTXYNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 5-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIE9GkpKjoIbYShDSVnF2FrzzGUQDefAAKeBQACbuKASA2ctO0AAS8BSDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE9WkpKjrHuRc9jvfjuoP7_PMTjJ1WAAKcBQACbuKASLQUlXQ7wi8cNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE9mkpKjoPhPnEXbsMPO5gTzjRQb0jAAKfBQACbuKASBVR1coGuCypNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE92kpKjpfbVOAFw-cyRXNSc2LyHvNAAKgBQACbuKASEdFgvHR4B9eNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE-GkpKjpS_NwwFV5HpKyBtbyT3PwZAAKhBQACbuKASGGshXN8tIcNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE-WkpKjrCj-kX1d4ucmCSuPT26zkDAAKiBQACbuKASCFYJCT35V2VNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE-mkpKjrG-moj5LzrEdI-2nSSKMpdAAKjBQACbuKASF_lXHj_vJ_HNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE-2kpKjq2sWjhgXXSlkVIu-zrnAngAAKkBQACbuKASBFzYen4sEqRNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_GkpKjpUKZ102u9a9v2TBbPL77OpAAKlBQACbuKASHe2YleFaOqONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_WkpKjqEIOoX5izvl0KLWIPL1oJVAAKmBQACbuKASEewIo47pWlxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_mkpKjq_NuD-1NGUZvQVmFZphcsnAAKoBQACbuKASAiRdItaifsHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_2kpKjqbC0mKQ3JWbtKynEn-K-ogAAKnBQACbuKASIaqnZ84s6JtNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFAAFpKSo6w2uuy3g_9FcUvOA8kY8DEwACqQUAAm7igEj2VyNdHBy5zDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFAWkpKjpsZ68nIlxvwlzbD-d459_2AAKqBQACbuKASMQpyy6gWLXwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFAmkpKjoW10pTh1fORgcfepB0jAvPAAKuBQACbuKASI-BNFK1MZKTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFA2kpKjo-MxWU_1o3wwxS122PDwY0AAKxBQACbuKASEHOmWiPQDvaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFBGkpKjoHqXewSMoD-wmwLVn6FlKLAAKsBQACbuKASPoXoQkG2rNGNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFBWkpKjrqkRYFSraSZ0Slgp6SuO3uAAKtBQACbuKASNqCZG4UMoDvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFBmkpKjpHqIfT5g-wDXiCFD_14h6-AAKvBQACbuKASP_DAAHCfpqBfDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFB2kpKjo73_vErmg0Z-QzbRNkj2VJAAKwBQACbuKASISIFXS8Ipd0NgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 6-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFCWkpKoJQCqN_obFR7-hIdPuCLYiwAALZBQACbuKASCKK4uwS3JXvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFCmkpKoKEBy-5AAFrOVOr4CeXCNEkVQAC2gUAAm7igEhTROtJEQ4DrTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFC2kpKoJNEnSAPFVoL-Z3wsZlY7uyAALdBQACbuKASElLPqjI2LMINgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFDGkpKoIEuY2o8UiT6T6ktM8zylPwAALhBQACbuKASI-wTBLfIvQONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFDWkpKoJGAzZ0RxQgt8M3sCxfuUd3AALsBQACbuKASBko4l6uNREgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFDmkpKoK4dGy8-MjvdKXtTGb_JJNsAALuBQACbuKASGSBgyf4hjVeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFD2kpKoLvaY-sqxVxxDijaefOyrtQAALyBQACbuKASFLhK-KgwpbONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFEGkpKoLhB1IGfTtPJoCWoKGhiy7tAALxBQACbuKASPKRYZlvHzBwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFEWkpKoIEt_K3aM0di_fXnjTWwi3AAAL4BQACbuKASE3UWT6oqOffNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFEmkpKoIkF2oSB5XPf-Dk8uuv09iDAAL6BQACbuKASD4NVsHHlTrhNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFE2kpKoIxk7ypRB4cKiSp0Bg4hlsUAAL7BQACbuKASKRXsBTGNInVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFFGkpKoLYagg6LhvTBCR4imHDos0jAAMGAAJu4oBI6OSE6v8c5SE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFFWkpKoKGLjDVO7_9aZ8y1G58dkJsAAIGBgACbuKASKeeTLORtGmrNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFFmkpKoLqck2kEtku0MHLoju7ljLoAAIHBgACbuKASLwqjhXPamIXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFF2kpKoJlKkev0fvirhr8fLpfVAlCAAIIBgACbuKASMFt-8icYm5xNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFGGkpKoI6NDfZOi9SsJ_pNC2nvPzLAAIKBgACbuKASMKpMA1sZRBeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFGWkpKoIqq5VCaRO_pwKYzdSo1Xv1AAIJBgACbuKASNGWi4GzDrSsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFGmkpKoJZk8s6CVZBuWkiC2zTkX0aAAILBgACbuKASNsIr3ePYR4fNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFG2kpKoKultJO55byorGkOfK7LaZwAAIMBgACbuKASPKqQP5jLOnjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFHGkpKoLgck7Cuur08qW4rPsPJcASAAINBgACbuKASAfe2zVfOhx_NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 7-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFHmkpKtYV6PRr-zLMyHkVFIs7wa8uAAIlBgACbuKASKnD9XtooHKcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFH2kpKtYB98Jld5SNxm2xn8GU4mnJAAIqBgACbuKASDOKMqSpoCfINgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFIGkpKtbEHd3lUWol2bdb-3E7hsfPAAImBgACbuKASPvNHk4URYRYNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFIWkpKtYYnFoXTa46H4qfRy0OHQ-WAAI6BgACbuKASJS0JhLdgdOLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFImkpKtbnYoysEpOAYrD88qwvxn1dAAJMBgACbuKASPz3xaBFYI5mNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFI2kpKtY6y9L3wneYLG2zD7w5573XAAJPBgACbuKASF0rC-WsGu7uNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJGkpKtZxGExLIT3FHLDuBCJvuR1bAAJeBgACbuKASF51tll_4nQ8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJWkpKtbvzQ-scXbJjCJh-OdJlfc7AAJTBgACbuKASBpEwAvqyyBdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJmkpKtZ4durgZB017hHtyRfwHKt-AAJbBgACbuKASGQ1W3X8MKqBNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJ2kpKtaEMVEsvDGq4GOBtiVdktn7AAJnBgACbuKASDgYFfjyRsq3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFKGkpKtZmr2pt-PiFWs8h39YPWFWgAAJiBgACbuKASFOWBGQ2vRVjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFKWkpKtbKUiQRVBtpFhs7NoZFjUO1AAJvBgACbuKASHHzuh8rAh1nNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFKmkpKtZwgvf-z9fXePdisRlwkxLBAAJxBgACbuKASEbtSYZeWD21NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFK2kpKtaKWB9AsodbL4UrQ-d3dbLmAAJuBgACbuKASLqGW8NLDb0XNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFLGkpKtaUCu97qmwqWN8vCdmXHz7xAAJgBgACbuKASDcQr7gi41AJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFLWkpKtaePxPjjP9c9AG9foYlJNBGAAKcBgACbuKASM9FPDj7RPe5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFLmkpKtYWOEdTaWhmlfWFN1guf18yAAKdBgACbuKASJV9UOlP1wmQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFL2kpKtYAAfFZyh8P6nAsFN8SbnvUuAACaAYAAm7igEjPgTachDo3xTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFMGkpKtYgr_170RRruDg8O-mPqwABMQACngYAAm7igEgyWd_pIGxtBjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFMWkpKtYxpOQZ2AWuy8jRBa33e4NNAAKhBgACbuKASExejzcQP4Q5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFMmkpKtZ9JBB1M474MFHUQ5HhxMBoAAKkBgACbuKASBszAuX1wlnINgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFM2kpKtY6Ux6Cp5KOKib78zx9CXeRAAKwBgACbuKASKwksiLGtIeFNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFNGkpKtZ9iiSEomelbGshpder1bCjAAK7BgACbuKASBF_Qat5tFYKNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFNWkpKtYGrOSbOakbWtHYb5rsQVZoAAK8BgACbuKASNxV0j7URBD_NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 8-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFN2kpKzoIxKVUtetEa2R5TEnyelO3AAKKBwACbuKASN9lc7uOb2oSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFOGkpKzquow0xrhMWrGIzbCo5yJFnAAJuBQACbuKISBMW0WXJHUb9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFOWkpKzpnqY35m5Hm4xfune9iwNRaAAJvBQACbuKISOjdRP0qetJsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFOmkpKzpIhFwuUEiuU4spw_5kU44lAAJwBQACbuKISNL0uvSOQfHiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFO2kpKzrfwS9hqBMoRk0xboG_DEqlAAJxBQACbuKISKG8o4DXkJvWNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFPGkpKzqEJUUZAAHjof3TiN-3lKahUAACcgUAAm7iiEhSLD0LLWDb1zYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFPWkpKzq01ohSPr21GqTckujgEF1pAAJzBQACbuKISMaFImcMvnVANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFPmkpKzqhh7pEjT2VlXHoHT8DF6_oAAJ0BQACbuKISCfZGkvodNrFNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFP2kpKzrawLAVDmGRX7LL5_8Cp1fEAAJ1BQACbuKISOAOhbHfBpagNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFQGkpKzr8BRd-Fa_n2UJ6XRBLzOHAAAJ2BQACbuKISBDUvUZB0gTjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFQWkpKzpE_3gPtVmAC39J5DaxWlY4AAJ3BQACbuKISKU5JR2BdUk-NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFQmkpKzqi_jtSuSBIS3QJuFAXRpo7AAJ4BQACbuKISLtzcQe5kduXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFQ2kpKzrGk-45c8zLhFWzIWByKBktAAJ6BQACbuKISNCQfom6r4y8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFRGkpKzoEHgqnlOEOd7EQucd_kN3nAAJ7BQACbuKISJUlSS4e5OWANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFRWkpKzrI-RBLNbuHa0s37aDQ44FTAAKFBQACbuKISEVpJCCX1s48NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFRmkpKzoTpW-2PkW-qvEpX0ZmUuElAAKGBQACbuKISMz-jpl9dWKHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFR2kpKzp8GKtzbNjpBUmhoBOrahI1AAKJBQACbuKISKQI7zGqG7cHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFSGkpKzqCUsIj5RB9XGA_9JSbwPGXAAJ5BQACbuKISIRKKrRUpE9nNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFSWkpKzoklLl7UjQ0sGZ5XkKXWC9gAAJ-BQACbuKISEZJc-CpIGyqNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFSmkpKzqNtYcKkDkP1siv_baNLqekAAKMBQACbuKISDfh8hG-SF3KNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFS2kpKzpcd2KIFn_RVep8vL_2wi9HAAKPBQACbuKISASigpTEmMBbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFTGkpKzoJqEUEl0pIFZ8x5xHgIze_AAJEAQACotwSAAGcFbdYyKOKSjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFTWkpKzoC_PL3Zyz3qrJD5XeXQ5e9AAKqBgACzNCZSE-7FZCbDvUONgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 9-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFT2kpK-BWH-WQ9NGSXs6Bhwea1fQeAAL5BQACbuKISLY28_A2a9Q5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFUGkpK-CNEJILXlJLjBJipvEfXyMEAAL8BQACbuKISOX-mkOTGAdyNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFUWkpK-B4tqxZDhgoqPZmY7P2veJCAAIGBgACbuKISAEft4q8D0pCNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFUmkpK-AzB6rwVYadAQN2S379Y4zoAAIIBgACbuKISDx8gl1stB9ANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFU2kpK-DGO0HFwx1JBtJe59V2Z61BAAIJBgACbuKISNT8PzevgWycNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFVGkpK-Bao_VtbL_SxQfaaJnoAAFYpQACCgYAAm7iiEhlsra3_kGGDjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFVWkpK-D3PdNDYJ5hsbgVKnGYCWp7AAILBgACbuKISEzvhTYoB0m3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFVmkpK-DAnjpqi_27p9DvI2DD_8TMAAIMBgACbuKISM4yQJfCjFIONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFV2kpK-Az9A8uZ0uyBGugUD_zUlvvAAINBgACbuKISO-2d-xO-Wr1NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFWGkpK-ACrqGiTIkntBel-grjyOQKAAIOBgACbuKISKFSvaa8DgNgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFWWkpK-CMI8uXPYsiT5LrOVQVF1PkAAIPBgACbuKISHYDXgHF164xNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFWmkpK-BL4cMRjb81YlQIB_FEUrl-AAIQBgACbuKISCRcPjgWryLwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFW2kpK-BBQJ1wEcA2dSbkJHnkXGNFAAIRBgACbuKISLnn35iuJF9gNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFXGkpK-DYCuIgxH0-NeCIQTcj146QAAISBgACbuKISKsPr1Zh30l-NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFXWkpK-BfjUdCtqjThUOot_0xhHGSAAITBgACbuKISEHvkylGCD2VNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFXmkpK-BSnj-XEjyLSZi0Tonz5AupAAIUBgACbuKISOJvI7Jf0lbaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFX2kpK-CfIp3kPXBg1Jir2YxYwhX0AAIVBgACbuKISC_gXkHesLJPNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFYGkpK-CezS0wztCl1JRD2Nof6dH2AAIWBgACbuKISJyHL7UWyOBKNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFYWkpK-AttIUvKqOmJ_VH1ebksEd-AAIXBgACbuKISIOVMnvEB8xONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFYmkpK-DBhUSOUP_bTF7I2ztuOgxBAAIYBgACbuKISJRDO5TfUzInNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 10-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFZGkpLEFdRdYXBl6D_8aAmYWZO8jOAALlBgACbuKISN0H4P3WRk8RNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZWkpLEFG6yNmaILKLrZFCz6iTX71AALnBgACbuKISJwqewABsIwnLjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZmkpLEGMwcq57VEDhZF_1cxuVGHgAALtBgACbuKISKY8xwo8WxUNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZ2kpLEEzNY7rmZkGmbzCTpcmXD4GAALyBgACbuKISJRoL_YM-whNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFaGkpLEETFaX_JR4nz3nF7DjxvXVEAAL1BgACbuKISMrlVGM91y8_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFaWkpLEEoG3VwOgfwNdXVMYIU2erPAAL2BgACbuKISArnHLZR9ixzNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFamkpLEHKECVzVx2B12pyPsaGUOnvAAL5BgACbuKISN5NBqT6h1lxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFa2kpLEEdXUgAAYLzOGVgDLsG7H5h5gAC-AYAAm7iiEjocH_aju9SoDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFbGkpLEE7d3h4olZv1FpwgyOQJl8vAAL3BgACbuKISIKplZSAsS2KNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFbWkpLEH3MzIvSUbGcBmTcKZwtGuAAAL6BgACbuKISFWAr7Fpa_2ZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFbmkpLEEi6BVHJ2rELzk0uhFt_NgFAAL7BgACbuKISCku9hG411bRNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFb2kpLEHhRdTXaaRGPhcegYZDuQMkAAL8BgACbuKISJ5IxnT9Pzu1NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFcGkpLEHBQl7hvScd2XR5ojVHdjYBAAL9BgACbuKISIUWKPWPp9lKNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFcWkpLEGXTRsnWI6owoOjOIxLToAmAAL-BgACbuKISOS-NlsmsQ15NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFcmkpLEFz21Wpg6lQGw7AOfXc0XzcAAIEBwACbuKISJnH4HDs5klUNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFc2kpLEEICrFunvPWcC0ZlMYQQuAQAAMHAAJu4ohIXpClVsSqcYk2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFdGkpLEEdWsfzKbccus9ZBZtHbW6oAAL_BgACbuKISEf2NGknPcJ8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFdWkpLEHfjTJ0L0JRsnm5oVhZUO4wAAICBwACbuKISBvu1wKw3e0hNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFdmkpLEFO2tZwMbajnLB-o-0YRCFVAAIDBwACbuKISObSoNuJlWY8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFd2kpLEFS8j3RO_wsd4OA5ybSnmIDAAIBBwACbuKISN9mjc59aJfaNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📗 11-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFeWkpLIOKYzcaIi4_QxL4SK-MS-hJAAL7BgACzNCZSKaTG_zmS64mNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFemkpLIMLN1n5Jj9Gz0Xv10Se7qO8AAL8BgACzNCZSKr--QImrv1ENgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFe2kpLIM-Fe_Vi3AFKmYZ1mmxo5GfAAL_BgACzNCZSOhnHb4iSLafNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFfGkpLIOMgRyg6CNh0mJbvHtbrwElAAIEBwACzNCZSOKayekAAYHIFTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFfWkpLIMnAlmV1_QsfTO2mcDu8FUrAAIFBwACzNCZSLzeXkUf53KsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFfmkpLIO4BUsbA0KVN7I1fC6wpAe6AAIHBwACzNCZSJ-c5DpQHZsFNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFf2kpLIN0MPcTtIBFg_AUGTfo9PvyAAIIBwACzNCZSAjhkGYN7XazNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFgGkpLIOYI1zuSRtVX9KsywambsuIAAIJBwACzNCZSFEOKxOlzhaMNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFgWkpLIN3y9eKN1dqQkVXMnmW0ws4AAIKBwACzNCZSFIN5zcNFk3TNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFgmkpLIPNM0n9-piDDOtZvmbQK_oxAAILBwACzNCZSPOy3VfDhY19NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFg2kpLIM3-yn7wGmAr2rVTJuAZijRAAIMBwACzNCZSN_lzToLLvW3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFhGkpLIPHORriZhKkzKqPwVz0LBjRAAINBwACzNCZSMLejKmi8MAbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFhWkpLIPqIYdxpSCCTNzxpU5cYKpHAAIOBwACzNCZSDfejR8gSEhPNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFhmkpLIN4kTin6_7yw1u654vk9__mAAIPBwACzNCZSC9pX0plReIcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFh2kpLINvakg6Pbl8VjAlUcVjPutIAAIWBwACzNCZSLw_5AcSDBJANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFiGkpLINKnRFFYnjZ4Uqp7t5KKoFcAAK4CAACUxARS70TckeT_CfoNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🇺🇿 Ona tili")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEqmkpKDx1hpMTWa1HryS8Q4XKKX1KAAIRCQACPJN5SNh32lIc_YJoNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIExWkpKNgmQ6ibOiZDJO3OrlN7qbcnAAJwCQACPJN5SGf4AAEhPFrFPTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE22kpKUwhWeEGiEacjv1_tW6azGr3AAIQCgACPJN5SEkI24Xx8V4BNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE7GkpKdlclE66ItsFB1KvURkF2KMkAAJpBQACbuKASHRey2kvowwuNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFAWkpKjpsZ68nIlxvwlzbD-d459_2AAKqBQACbuKASMQpyy6gWLXwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFFmkpKoLqck2kEtku0MHLoju7ljLoAAIHBgACbuKASLwqjhXPamIXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFLmkpKtYWOEdTaWhmlfWFN1guf18yAAKdBgACbuKASJV9UOlP1wmQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFRmkpKzoTpW-2PkW-qvEpX0ZmUuElAAKGBQACbuKISMz-jpl9dWKHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFYmkpK-DBhUSOUP_bTF7I2ztuOgxBAAIYBgACbuKISJRDO5TfUzInNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFdWkpLEHfjTJ0L0JRsnm5oVhZUO4wAAICBwACbuKISBvu1wKw3e0hNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFfWkpLIMnAlmV1_QsfTO2mcDu8FUrAAIFBwACzNCZSLzeXkUf53KsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFiGkpLINKnRFFYnjZ4Uqp7t5KKoFcAAK4CAACUxARS70TckeT_CfoNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📚 Adabiyot")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIGp2kpLfj5cojGeCwB6l_MT1EXOMZFAAKdBQACbuKASF_vNoGy4fWFNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE9GkpKjoIbYShDSVnF2FrzzGUQDefAAKeBQACbuKASA2ctO0AAS8BSDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFCWkpKoJQCqN_obFR7-hIdPuCLYiwAALZBQACbuKASCKK4uwS3JXvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFCmkpKoKEBy-5AAFrOVOr4CeXCNEkVQAC2gUAAm7igEhTROtJEQ4DrTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFImkpKtbnYoysEpOAYrD88qwvxn1dAAJMBgACbuKASPz3xaBFYI5mNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFN2kpKzoIxKVUtetEa2R5TEnyelO3AAKKBwACbuKASN9lc7uOb2oSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFUmkpK-AzB6rwVYadAQN2S379Y4zoAAIIBgACbuKISDx8gl1stB9ANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFaGkpLEETFaX_JR4nz3nF7DjxvXVEAAL1BgACbuKISMrlVGM91y8_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFaWkpLEEoG3VwOgfwNdXVMYIU2erPAAL2BgACbuKISArnHLZR9ixzNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFeWkpLIOKYzcaIi4_QxL4SK-MS-hJAAL7BgACzNCZSKaTG_zmS64mNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIGsWkpLfhIBua9o-AJCbZyU9cR-U6SAAIxCAACa5RRS3OgsSEj2I-mNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🇬🇧 Ingliz tili")
async def qaytish(message: types.Message):
    text='''@English_books_new - Ushbu kanaldan ko'proq ingliz tili kitoblarini yuklab olishingiz mumkin.

@English_grammar_together - Ushbu kanalda ingliz tili grammatikasini 0 dan boshlab o'rganishingiz mumkin.

@New_vocabulary - Ushbu kanal orqali ingliz tilidan so'z boyligingizni yaxshilashingiz mumkin.'''
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFEmkpKoIkF2oSB5XPf-Dk8uuv09iDAAL6BQACbuKASD4NVsHHlTrhNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFH2kpKtYB98Jld5SNxm2xn8GU4mnJAAIqBgACbuKASDOKMqSpoCfINgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFKWkpKtbKUiQRVBtpFhs7NoZFjUO1AAJvBgACbuKASHHzuh8rAh1nNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFPmkpKzqhh7pEjT2VlXHoHT8DF6_oAAJ0BQACbuKISCfZGkvodNrFNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFP2kpKzrawLAVDmGRX7LL5_8Cp1fEAAJ1BQACbuKISOAOhbHfBpagNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFUGkpK-CNEJILXlJLjBJipvEfXyMEAAL8BQACbuKISOX-mkOTGAdyNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFWmkpK-BL4cMRjb81YlQIB_FEUrl-AAIQBgACbuKISCRcPjgWryLwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZWkpLEFG6yNmaILKLrZFCz6iTX71AALnBgACbuKISJwqewABsIwnLjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFhmkpLIN4kTin6_7yw1u654vk9__mAAIPBwACzNCZSC9pX0plReIcNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
    await message.answer(text)
@dp.message_handler(text="🇩🇪 Nemis tili")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIErmkpKDx1g6NJRlFbzHjSznI23EI6AAIVCQACPJN5SICUI6UToq-TNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEvGkpKNhAgFYynJmw9F1lEmOoT6D6AAJSCQACPJN5SGuPK5H2a89hNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEwmkpKNjpQ40fyDezoeCv4EZsGHUvAAJqCQACPJN5SIk9grdovOc_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE2GkpKUxHXnqy5RmGKQLlM3Xirw58AAIJCgACPJN5SNKplMls3W3LNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE2WkpKUxyWV2G_UK0W5VjqtbYqKa6AAIHCgACPJN5SGrEwU6JEZvVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE5GkpKdkBwib70s1Acjf79kgbRwb3AAI-CgACPJN5SL39MktoouFNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_mkpKjq_NuD-1NGUZvQVmFZphcsnAAKoBQACbuKASAiRdItaifsHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFAAFpKSo6w2uuy3g_9FcUvOA8kY8DEwACqQUAAm7igEj2VyNdHBy5zDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFF2kpKoJlKkev0fvirhr8fLpfVAlCAAIIBgACbuKASMFt-8icYm5xNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFIWkpKtYYnFoXTa46H4qfRy0OHQ-WAAI6BgACbuKASJS0JhLdgdOLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFLWkpKtaePxPjjP9c9AG9foYlJNBGAAKcBgACbuKASM9FPDj7RPe5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFRGkpKzoEHgqnlOEOd7EQucd_kN3nAAJ7BQACbuKISJUlSS4e5OWANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFSWkpKzoklLl7UjQ0sGZ5XkKXWC9gAAJ-BQACbuKISEZJc-CpIGyqNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFYWkpK-AttIUvKqOmJ_VH1ebksEd-AAIXBgACbuKISIOVMnvEB8xONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZmkpLEGMwcq57VEDhZF_1cxuVGHgAALtBgACbuKISKY8xwo8WxUNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIGzmkpL4Bx3HlVKmUjjg0HkHiP5UBBAAJCBgAC453YSjfL6u8Y2r86NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🇫🇷 Fransuz tili")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEr2kpKDzrWidu47Grrqhx0YAe6kM6AAMJAAI8k3lI6CtajNHpGHM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEx2kpKNj0bnKLogABIDbZtnN8qMP5nwACdgkAAjyTeUhqY9bQ4AL4KzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEy2kpKNjrF0jtRzoetY6QU-YvRJ6aAAKyAwACYwXgSO4s6f-8yde8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEzWkpKUwhjG5XZNK-Fo6-_it_2PSBAAKxCQACPJN5SE90PGqw1ImbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE1GkpKUw1KZxjYGOZj47HHa62cnM2AALvCQACPJN5SL4cL_r9YkJgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE42kpKdlI0hYBeJmmgyGC95Df7xn6AAI6CgACPJN5SGNWc4XpG4p9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE92kpKjpfbVOAFw-cyRXNSc2LyHvNAAKgBQACbuKASEdFgvHR4B9eNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFBGkpKjoHqXewSMoD-wmwLVn6FlKLAAKsBQACbuKASPoXoQkG2rNGNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFDWkpKoJGAzZ0RxQgt8M3sCxfuUd3AALsBQACbuKASBko4l6uNREgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFFGkpKoLYagg6LhvTBCR4imHDos0jAAMGAAJu4oBI6OSE6v8c5SE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFHmkpKtYV6PRr-zLMyHkVFIs7wa8uAAIlBgACbuKASKnD9XtooHKcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFIGkpKtbEHd3lUWol2bdb-3E7hsfPAAImBgACbuKASPvNHk4URYRYNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFOWkpKzpnqY35m5Hm4xfune9iwNRaAAJvBQACbuKISOjdRP0qetJsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFOmkpKzpIhFwuUEiuU4spw_5kU44lAAJwBQACbuKISNL0uvSOQfHiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFT2kpK-BWH-WQ9NGSXs6Bhwea1fQeAAL5BQACbuKISLY28_A2a9Q5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFV2kpK-Az9A8uZ0uyBGugUD_zUlvvAAINBgACbuKISO-2d-xO-Wr1NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZGkpLEFdRdYXBl6D_8aAmYWZO8jOAALlBgACbuKISN0H4P3WRk8RNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🇷🇺 Rus tili")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEuGkpKDzP_EPmmCaQsP9Gi7kxVaNTAAKaAgACWJX5SlbjQsg_T7i4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEv2kpKNh-MLbTGGQbln2_VFfWlmBZAAJjCQACPJN5SPzgofIk1h2kNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE3WkpKUySN5FQIJeDvdiS0hm6kl30AAIXCgACPJN5SL0u6AFzsG1rNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE6GkpKdnkQXJ9uXBbFfkC7FC6DmurAAJqBQACbuKASNm6XjDMZKIZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE8WkpKdnEAZ4P6toJAoGU5Uv3pAqqAAJuBQACbuKASDxs_Wa_ZY49NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE9WkpKjrHuRc9jvfjuoP7_PMTjJ1WAAKcBQACbuKASLQUlXQ7wi8cNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFGWkpKoIqq5VCaRO_pwKYzdSo1Xv1AAIJBgACbuKASNGWi4GzDrSsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFMWkpKtYxpOQZ2AWuy8jRBa33e4NNAAKhBgACbuKASExejzcQP4Q5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFUWkpK-B4tqxZDhgoqPZmY7P2veJCAAIGBgACbuKISAEft4q8D0pCNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFZ2kpLEEzNY7rmZkGmbzCTpcmXD4GAALyBgACbuKISJRoL_YM-whNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFf2kpLIN0MPcTtIBFg_AUGTfo9PvyAAIIBwACzNCZSAjhkGYN7XazNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFTWkpKzoC_PL3Zyz3qrJD5XeXQ5e9AAKqBgACzNCZSE-7FZCbDvUONgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🗺 Geografiya")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIE-GkpKjpS_NwwFV5HpKyBtbyT3PwZAAKhBQACbuKASGGshXN8tIcNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFEGkpKoLhB1IGfTtPJoCWoKGhiy7tAALxBQACbuKASPKRYZlvHzBwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJGkpKtZxGExLIT3FHLDuBCJvuR1bAAJeBgACbuKASF51tll_4nQ8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFPGkpKzqEJUUZAAHjof3TiN-3lKahUAACcgUAAm7iiEhSLD0LLWDb1zYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFXGkpK-DYCuIgxH0-NeCIQTcj146QAAISBgACbuKISKsPr1Zh30l-NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFb2kpLEHhRdTXaaRGPhcegYZDuQMkAAL8BgACbuKISJ5IxnT9Pzu1NgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🔍 Tarix")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFGGkpKoI6NDfZOi9SsJ_pNC2nvPzLAAIKBgACbuKASMKpMA1sZRBeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJ2kpKtaEMVEsvDGq4GOBtiVdktn7AAJnBgACbuKASDgYFfjyRsq3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFMGkpKtYgr_170RRruDg8O-mPqwABMQACngYAAm7igEgyWd_pIGxtBjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFQWkpKzpE_3gPtVmAC39J5DaxWlY4AAJ3BQACbuKISKU5JR2BdUk-NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFSmkpKzqNtYcKkDkP1siv_baNLqekAAKMBQACbuKISDfh8hG-SF3KNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFTGkpKzoJqEUEl0pIFZ8x5xHgIze_AAJEAQACotwSAAGcFbdYyKOKSjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFXWkpK-BfjUdCtqjThUOot_0xhHGSAAITBgACbuKISEHvkylGCD2VNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIG_WkpMR4oor0RWyJ4wJEQtq9zwc6eAAIZBgACbuKISMhCpm8pRtbONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFbWkpLEH3MzIvSUbGcBmTcKZwtGuAAAL6BgACbuKISFWAr7Fpa_2ZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFcWkpLEGXTRsnWI6owoOjOIxLToAmAAL-BgACbuKISOS-NlsmsQ15NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFcmkpLEFz21Wpg6lQGw7AOfXc0XzcAAIEBwACbuKISJnH4HDs5klUNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFemkpLIMLN1n5Jj9Gz0Xv10Se7qO8AAL8BgACzNCZSKr--QImrv1ENgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFfmkpLIO4BUsbA0KVN7I1fC6wpAe6AAIHBwACzNCZSJ-c5DpQHZsFNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFhGkpLIPHORriZhKkzKqPwVz0LBjRAAINBwACzNCZSMLejKmi8MAbNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🔬 Fizika")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFC2kpKoJNEnSAPFVoL-Z3wsZlY7uyAALdBQACbuKASElLPqjI2LMINgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFDGkpKoIEuY2o8UiT6T6ktM8zylPwAALhBQACbuKASI-wTBLfIvQONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJWkpKtbvzQ-scXbJjCJh-OdJlfc7AAJTBgACbuKASBpEwAvqyyBdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFVmkpK-DAnjpqi_27p9DvI2DD_8TMAAIMBgACbuKISM4yQJfCjFIONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFbmkpLEEi6BVHJ2rELzk0uhFt_NgFAAL7BgACbuKISCku9hG411bRNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFhWkpLIPqIYdxpSCCTNzxpU5cYKpHAAIOBwACzNCZSDfejR8gSEhPNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🔢 Matematika")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEq2kpKDzPvk6Ol0sZR69CGN4jvz84AAIXCQACPJN5SFwJns6ruk_wNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIErGkpKDzgUVX4hQw3Hddnd9TVtBbhAAIWCQACPJN5SDsSC3eBb6zgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEymkpKNgIOVorOivLEbuwCgPRNpRgAAJ_CQACPJN5SCN25MZKz6aBNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE12kpKUxTp_6sdBzuD34PqFF6XeoNAAIBCgACPJN5SKn_VwvonbAGNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE7mkpKdluPl-eO1B3Wz4xf8o9kL-WAAJjBQACbuKASJ9tRjC6_zSfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_WkpKjqEIOoX5izvl0KLWIPL1oJVAAKmBQACbuKASEewIo47pWlxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFE2kpKoIxk7ypRB4cKiSp0Bg4hlsUAAL7BQACbuKASKRXsBTGNInVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFI2kpKtY6y9L3wneYLG2zD7w5573XAAJPBgACbuKASF0rC-WsGu7uNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFJmkpKtZ4durgZB017hHtyRfwHKt-AAJbBgACbuKASGQ1W3X8MKqBNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFKGkpKtZmr2pt-PiFWs8h39YPWFWgAAJiBgACbuKASFOWBGQ2vRVjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFOGkpKzquow0xrhMWrGIzbCo5yJFnAAJuBQACbuKISBMW0WXJHUb9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFO2kpKzrfwS9hqBMoRk0xboG_DEqlAAJxBQACbuKISKG8o4DXkJvWNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFU2kpK-DGO0HFwx1JBtJe59V2Z61BAAIJBgACbuKISNT8PzevgWycNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFWGkpK-ACrqGiTIkntBel-grjyOQKAAIOBgACbuKISKFSvaa8DgNgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFc2kpLEEICrFunvPWcC0ZlMYQQuAQAAMHAAJu4ohIXpClVsSqcYk2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFd2kpLEFS8j3RO_wsd4OA5ybSnmIDAAIBBwACbuKISN9mjc59aJfaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFe2kpLIM-Fe_Vi3AFKmYZ1mmxo5GfAAL_BgACzNCZSOhnHb4iSLafNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🩺 Biologiya")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIE9mkpKjoPhPnEXbsMPO5gTzjRQb0jAAKfBQACbuKASBVR1coGuCypNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFDmkpKoK4dGy8-MjvdKXtTGb_JJNsAALuBQACbuKASGSBgyf4hjVeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFNGkpKtZ9iiSEomelbGshpder1bCjAAK7BgACbuKASBF_Qat5tFYKNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFRWkpKzrI-RBLNbuHa0s37aDQ44FTAAKFBQACbuKISEVpJCCX1s48NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFVGkpK-Bao_VtbL_SxQfaaJnoAAFYpQACCgYAAm7iiEhlsra3_kGGDjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFbGkpLEE7d3h4olZv1FpwgyOQJl8vAAL3BgACbuKISIKplZSAsS2KNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFgmkpLIPNM0n9-piDDOtZvmbQK_oxAAILBwACzNCZSPOy3VfDhY19NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🌡 Kimyo")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIFbGkpLEE7d3h4olZv1FpwgyOQJl8vAAL3BgACbuKISIKplZSAsS2KNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFK2kpKtaKWB9AsodbL4UrQ-d3dbLmAAJuBgACbuKASLqGW8NLDb0XNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFSGkpKzqCUsIj5RB9XGA_9JSbwPGXAAJ5BQACbuKISIRKKrRUpE9nNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFXmkpK-BSnj-XEjyLSZi0Tonz5AupAAIUBgACbuKISOJvI7Jf0lbaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFdmkpLEFO2tZwMbajnLB-o-0YRCFVAAIDBwACbuKISObSoNuJlWY8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFgGkpLIOYI1zuSRtVX9KsywambsuIAAIJBwACzNCZSFEOKxOlzhaMNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🏃‍♂ Jismoniy tarbiya")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIEtmkpKDyYO06u5lL9U6BWxS4d00hmAAIHCQACPJN5SNBhbsoakqoTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIEvmkpKNhU7LYHi3S96mAdqRpUmCbkAAJlCQACPJN5SKQH1RCnqeIAATYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE0WkpKUyNNPNjBiNCIxtp8pwC8EbJAALICQACPJN5SMIsv76r0CDbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE5mkpKdmdt0zMGJnXPUQqeIc4jdmyAAJhBQACbuKASNMIvqlD4n6ENgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE_GkpKjpUKZ102u9a9v2TBbPL77OpAAKlBQACbuKASHe2YleFaOqONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIFL2kpKtYAAfFZyh8P6nAsFN8SbnvUuAACaAYAAm7igEjPgTachDo3xTYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 1-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIEqWkpKDy7QLkTsL7CQTimIoxkQy7lAALCCgACa75gUNy_g87z5GLLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHNWkpMwVJVSxkydo2l2Z5dVUa1rjmAAIgCQACPJN5SBJA4sZtWJB8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHNmkpMwXW2jxdjq7nt2vebbIN9MagAAItCQACPJN5SNp3pnDYmkFANgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHN2kpMwXnQ1xId8CSS1jbpgk78AEGAAImCQACPJN5SBjCn90p4aFUNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHOWkpMwXwVq4gDYxU7nmeGpxbsG-lAAIlCQACPJN5SF7VhSx3vFSwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHOmkpMwU30KxWkAlksV-QRT03AdnfAAL0CQACl8dhSBEnSYJIEZoaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHO2kpMwUWc6R45Mi6KwKeZV0ZYRaeAAI4CQACPJN5SCJ9fghowm3JNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHPGkpMwUlKiIfB4VlSY9PPJASFDePAAIjCQACPJN5SM7dvXUOWaA2NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHPWkpMwXiswQ7ssw2Zu6yOf-YG7TIAAIcCQACPJN5SHgUC3mkpEBPNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHPmkpMwX86hCldeX69WAKG0k2EAqmAAIdCQACPJN5SIrgr_6_CN00NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHP2kpMwW9rfNxadarXFoG1FHKMnhEAAIfCQACPJN5SNzx9vIMQ33NNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHQGkpMwXySPMuGa4Iwqh7RO5B3Dp1AAIwCQACPJN5SNcdWp3eu5L2NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHQWkpMwW6Z2PsLJ6ykXQZLWfXMZiJAAIrCQACPJN5SAngg_iKfl7SNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHQmkpMwWn2toQ_QeZUpPRtR5TUl6sAAI0CQACPJN5SHZ-Ds7lwiliNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHQ2kpMwV3CXgbl9ZQGc-fuzpmdzeZAAIiCQACPJN5SA8d3Cl6Mv7CNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 2-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHRWkpM1EV8ilL7hgS1F0yjqUWXCgTAAKgCQACPJN5SMlhKQnpXzNaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHRmkpM1FV37QYaVbFQil3DLjQGt_RAAKhCQACPJN5SLX2P40I7JBCNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHR2kpM1H3V0USYfV2r7fYj9Zs_qv4AAKiCQACPJN5SHdjGXG2GHI9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHSGkpM1HgKOV7n8sF8QpyZBJde_-rAAJeCQACPJN5SIwIuswp0DH1NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHSWkpM1G6OOUwXYYIKTpRy23IguOQAAKECQACPJN5SK0hYllH10A5NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHSmkpM1GZTYybOYP_sRpB2tuIiBAeAAKKCQACPJN5SIHdzT28AAGw9jYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHS2kpM1GYilRLlLHNwoAUE7gnVOxDAAKRCQACPJN5SLJ-QExy2RXkNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHTGkpM1H7K930wrps0dK_gDgkjJSrAAKWCQACPJN5SBp231soUOWvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHTWkpM1Fv5MUeVrMYtM_fzOxu3AEMAAKOCQACPJN5SCMLxclkAAG4bDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHTmkpM1ErOr9vp3kV6txcF5tjORanAAKbCQACPJN5SLLoizgpUXiLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHT2kpM1H9XlC6HD6WfKJtRB-yqJb3AAKcCQACPJN5SFsmJwABu00vITYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHUGkpM1EuDdbXaeBkUgQa9O3MzcbLAAKdCQACPJN5SFfsruqBFVFONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHUWkpM1Ee2X0hj8ojvGFPZ1T_gtsxAAKfCQACPJN5SHGOLOZTZmmZNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 3-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHU2kpNAfLIUFxtpKPhW_9WaVZQLxbAAIwCgACPJN5SArk7KU7V-NYNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHVGkpNAcH1dRQZ5Rsf4GNpWBlNRIiAAIyCgACPJN5SLOkSUiOLxQwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHVWkpNAckR6gxQIujCTH5PJUYHcGzAAI0CgACPJN5SHiLajQFMsQMNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE1WkpKUxUihp3fw6f4eUZzpj1ndtEAAI1CgACPJN5SCDUJue3DQ-wNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHV2kpNAeCRoqjUp--AxUKLvJHc7mJAAI2CgACPJN5SILM3tdWXf1TNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHWGkpNAeTG5Qgaaq1eE15PDLrgYt5AAI4CgACPJN5SDfpZd8b5V8INgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIE22kpKUwhWeEGiEacjv1_tW6azGr3AAIQCgACPJN5SEkI24Xx8V4BNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHWmkpNAca_DU7xjzbUdiICLuyPF1WAAIpCgACPJN5SCLTdDO7EHppNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHW2kpNAfa1jlKu_3QektdIyr54CpcAAIrCgACPJN5SHeqoC1qlXAwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHXGkpNAeEP6ZbKTDM87IWz1lTw5EaAAIqCgACPJN5SP6_XCCFo1rXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHXWkpNAcBt3KmmXUL_iSYz5_CF0jZAAIsCgACPJN5SC8Mx6aZQZMdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHXmkpNAfl786wPPWJlELIrkP_26_YAAItCgACPJN5SBIzh0vQpg1nNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHX2kpNAdVP-ixb6jHsQQNkEpZ_R-OAAIuCgACPJN5SAjYHwIN5ezLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHYGkpNAeLKAQkno2D6DNZRkPl6DMvAAIvCgACPJN5SDOeUrVPoKmsNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 4-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHYmkpNEXO8mYHAsr9boe24TU0_PiNAAJ5BQACbuKASPDVEkV7kZOwNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHY2kpNEUwUESFNRWzCAQ3mXLSlAxKAAJ7BQACbuKASNu-TnFMOaELNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHZGkpNEXhBXt37yr9xdgPFVwQSGrLAAJ6BQACbuKASM2Vb62AFB65NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHZWkpNEV_iUxDYh_MXuP7qfsC21BXAAJ3BQACbuKASCYLgiMlnIkjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHZmkpNEWyCC37gKaSurbDB-HmRJGMAAJ9BQACbuKASD3RtjgwXctONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHZ2kpNEVSuFSzKAhqbAntUwABr5BP9AACfgUAAm7igEj88EkIHBN7ETYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHaGkpNEWYCx0oTtZKy_A235X3kTx8AAJ_BQACbuKASDbSBR9YDwY9NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHaWkpNEW6gdrghux_1dUVypFq6AOfAAKABQACbuKASBxAof7eM2LfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHamkpNEW8-tRZqmNqJIvnbutTNsQDAAKBBQACbuKASLMt0I_DMsvUNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHa2kpNEX4S_8J-wyv7QuCDlHwJv-cAAKCBQACbuKASFQa3AQxoBI-NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHbGkpNEUTb3oHHONjkw4fl2CIN28cAAKDBQACbuKASKtUp8n4K1wuNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHbWkpNEUL0l1lEVAJS7A9qTeTF1mKAAKHBQACbuKASJ1y1WdQSK9zNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHbmkpNEUsmPvEFa6mj211E_hnqMlCAAKEBQACbuKASM89GFhdUP8UNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHb2kpNEWfGT8JH6qhiDgfQfOjbM1wAAKGBQACbuKASDrLT2lsVnn2NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHcGkpNEVgwGNylCRASdrFGTASWQSBAAKIBQACbuKASBFvjCmOnYa1NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 5-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHcmkpNHcFlZg3JU0whNUMI-igYXCMAAKzBQACbuKASNA2dFyZ_43ZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHc2kpNHfL4v2IxXeQcEJdJYhfihxcAAK0BQACbuKASJ8o8TGtHt5hNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHdGkpNHfm-I7qKh2n_SrNQw2htOsFAAKyBQACbuKASFwnL-kDHcPGNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHdWkpNHfUnsXgWGFR3MAvWYMryGEmAAK1BQACbuKASD_gjlOKYzyNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHdmkpNHfrDCoZSEeDURcmk88XW9EqAAK2BQACbuKASHtlmXdYozSrNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHd2kpNHdxakhcmW3BGMJ8zlCWYXh6AAK4BQACbuKASDDEnZy3tQ5UNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHeGkpNHesfpxJ-opzEmXnxXDBM_KbAAK3BQACbuKASGLf8HLpgv6jNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHeWkpNHd4BmhRwkM2dxLxIxXGRMSiAAK5BQACbuKASOGwE0vV0J2WNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHemkpNHfYcDfVkUJ1XT_VRCRCot-AAAK6BQACbuKASG2fTmTt74HeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHe2kpNHcokbA2QnxtT5ECEeSg7t9vAAK7BQACbuKASIYyrvhR5nGHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHfGkpNHeFg06Y4n9tXk_SsS9zekYhAAK8BQACbuKASAkzujiUcY1uNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHfWkpNHc7LL-WE5SSSa8ZNJ-5lTi7AAK9BQACbuKASCwvXEZM--eRNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 6-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHf2kpNRwTFfQU33yMtc0zqeTx02H6AAIOBgACbuKASBoInIa4zuQmNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHgGkpNRyMmVscJmqAJRLhVnXO0Jo1AAIPBgACbuKASG9jx9VBQw8dNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHgWkpNRyDeL2hzWdUqmSc5Pcvya6GAAIQBgACbuKASNf5z7TZyS4bNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHgmkpNRw-RnkbfkgogfxcLhRJ2enKAAISBgACbuKASDTjxS8-fTVbNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHg2kpNRzGxxwFLx_dV1pMYwABJC144QACEwYAAm7igEjxVkddL17V4TYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHhGkpNRwz4U_Q9lApX3xfnCtJT4U6AAIRBgACbuKASOmpKlHRBo4KNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHhWkpNRwW7o2RM8qwDGJZdI_DoCJ6AAIUBgACbuKASHGTYDSrIhCrNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHhmkpNRz-l5fHcojiwVxIEyTlPHcmAAIVBgACbuKASI9D_9jUTeTTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHh2kpNRxCTVzvmKyTH8I3vOuwSR8qAAIWBgACbuKASHXdVwABAfRClzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHiGkpNRzcPzxy7YKJ74LfSJGPHi3UAAIXBgACbuKASH6vAV1yWyvnNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHiWkpNRxRTrU2ZbWOe8uxovysj2MOAAIZBgACbuKASJMAAdQEcTgjJDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHimkpNRyeai_-cGwHpp0j9337a7HIAAIaBgACbuKASMTuSAABS0yI0jYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHi2kpNRx6Wc-rNq956bXapueggwMjAAIcBgACbuKASObCGcrwraJTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHjGkpNRyEAAHinZKqB_pcN39X5BKekAACGwYAAm7igEjQOv3ocqjh-DYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHjWkpNRwqcJE3gWKFiJu_q8lQa_XdAAIdBgACbuKASPFqpMHqUDK4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHjmkpNRzVuvzfz_s9LEoVGyGspFeMAAIeBgACbuKASG6SVCkt1KAyNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHj2kpNRyGWNoHgr_uc4RLsOXank7lAAIgBgACbuKASBVCND9vujiSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHkGkpNRwVKqsMAobwaO-dKJdDfGlsAAIfBgACbuKASDLFUGgFJ4t3NgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 7-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHkmkpNVmlGBGsmAsTm0UBD6tcjHDgAALVBgACbuKASLntccQKIpPqNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHk2kpNVmDveENGDUXVMn_IQ0HLMQ-AAK-BgACbuKASO7H_hElVqbiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHlGkpNVkj5PQakkyzsPRHH9ScUDBaAALABgACbuKASASD3sSNkVv8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHlWkpNVnKplBTmDcJpUe4XK3jYGu0AALBBgACbuKASM9lpiTHWHxcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHlmkpNVlUKVYPU5CNXfm8VAwCJ3IJAALCBgACbuKASBP7hVn_j45fNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHl2kpNVlEmw32u7hF5jaamAHwKywBAALDBgACbuKASPKJXRNRb0M0NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHmGkpNVlCCP_RK8Xaih_o6pnlqhXsAALEBgACbuKASIKRVklzIxxiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHmWkpNVne8b4nxVKFtUQZ17WUeh2UAALGBgACbuKASE70-WQFfkz1NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHmmkpNVng4TZF59DztrAxJKDh5xUTAALFBgACbuKASHK-qtZdlZbkNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHm2kpNVk404R8A6CJ_5cQEkiJJRwNAALHBgACbuKASBCmKdkRUxOVNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHnGkpNVk6FAnHFsUjHuvDvzqBQwHnAALIBgACbuKASPHTDn3h9UDXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHnWkpNVnZinFfLfVWzFmokOpFNboUAALSBgACbuKASP65ILwPQ8qaNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHnmkpNVkq1R5dPdGvLqOOEeTQK-YtAALQBgACbuKASPxxR62-e6LCNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHn2kpNVkr7E72hisAAYGqjItxoTG57QACyQYAAm7igEg-FkC72D-qcDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHoGkpNVnMEz-1v6omZy0B0v8rMTb0AALPBgACbuKASAQVUN9i64ptNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHoWkpNVkAAShm-pBo_p6Y2az0cNT7UAAC0wYAAm7igEi1VuN0OcHitTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHomkpNVmjYk-Qi7QQ5KExfifA63qrAALRBgACbuKASIV4xGR-DRTONgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHo2kpNVmZ1EoeWnCHQXFEcS2fjvPyAALUBgACbuKASECcfJvglA0vNgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 8-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHpWkpNZQyfxzQ4ZyCVyCNUgn_PXsdAAKsBQACbuKISNI8VBoaTz79NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHpmkpNZQcp-lTXqY8E7wQ4r5pp91cAAKkBQACbuKISCKlEqM21cwSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHp2kpNZRsnSvKowO3nKDk2OeTvyNaAALSBQACbuKISKsp5kk0IVCzNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHqGkpNZTrrykGEcxOhYN1k_-wYiw6AALcBQACbuKISMa3enQaGVyYNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHqWkpNZQs7Skl7m-IoxF_9x-nMmsyAALVBQACbuKISISk8Or2W6IYNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHqmkpNZRXCvNUtZuaO-I6vhK94bJHAALWBQACbuKISMo0h5UzGCOiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHq2kpNZRutvMVdd24Ib8tg6susFOdAALTBQACbuKISMMxgzVgnAeXNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHrGkpNZQKDOHbMWE_0sPSA6QazBMgAALdBQACbuKISBgYUQGAj7xfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHrWkpNZRTrGIsCR4ddEwH9X5BcN-GAALXBQACbuKISB1XkFBNgTCtNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHrmkpNZTnryi2lwyvX32pMIeg1-mIAALYBQACbuKISIp8FskGV30qNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHr2kpNZSVE9ghSnbOHRDHAAHafotPWgAC2QUAAm7iiEhehPqj-HbK0TYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHsGkpNZTFjjzDcjAepnm7cEE8gxzDAALaBQACbuKISNc6TYcn4x4INgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHsWkpNZRveeG-m2y1x8kGU7to-H_YAALbBQACbuKISCIDsAc-kGgAATYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHsmkpNZTzZDAk4Gd3h4x3rK4pAAHrYwAC3gUAAm7iiEjk5R7G2CCNfzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHs2kpNZQ-MtPNRiH3_PIjAuhvP0KQAALfBQACbuKISEHcaKwcrKZiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHtGkpNZScTz1SY4ZxGLnwEpiYJ-3oAALgBQACbuKISFxJWOotcsjoNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHtWkpNZT53su8d2fbC1dAR5ctlrSkAALiBQACbuKISHIYV5ADNPZfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHtmkpNZSoMyEKq7yTDg6wLnmeLxa8AALjBQACbuKISHbmpQbpTsh8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHt2kpNZQZFTZqUUx6g1MHV7Nq9LlBAALhBQACbuKISFfsa_c9iLFCNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 9-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHuWkpNdmSW8dkVeFIS27aQ9A-F_dNAAIbBgACbuKISF6VtxHm1vvjNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHumkpNdlHYiJUdwNsxMoVg7B119leAAIcBgACbuKISDrlbF2Mhc7MNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHu2kpNdnBdTDDox3R1Vg3stWpGazfAAIdBgACbuKISMocpkbvGCm7NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHvGkpNdmyIvOUQUuZBWAYoiT8h-hsAAIfBgACbuKISDPfscV2zwTzNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHvWkpNdmrivb75Fh9F5PeC6PlDwGoAAImBgACbuKISGP_9NeisaQcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHvmkpNdkYX47TxtOQl_0IDq859by2AAInBgACbuKISDwr3Ecdsdc8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHv2kpNdmDwljt9bhhcIpMLi-YVjNJAAIoBgACbuKISD6LTXvlWp6BNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHwGkpNdm3jBZSsc-vwyvbi-9DieN0AAIpBgACbuKISPw-lPkcerhcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHwWkpNdkE0A3NnTChNus-888hHzZsAAIqBgACbuKISFWB7DdUfRxgNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHwmkpNdnayT4tdRF42wub90XC23fgAAIrBgACbuKISLfgI1KrY8-8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHw2kpNdl_sqdeyW0hWcZKOxWizqN7AAIsBgACbuKISAZt_W63IBLlNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHxGkpNdny5NY3oQjD_fJNdFyQdc3MAAIeBgACbuKISH8xQJwDYvYHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHxWkpNdkiPOhMp8_fzwOO6F-J0YdrAAIhBgACbuKISKCBqJBTJUI3NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHxmkpNdnYRAekRsRUlXEIY4OCilihAAIgBgACbuKISBBoWI44n-7cNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHx2kpNdlXYMoxndocb9gsoNA8ytsXAAIiBgACbuKISINT1y6RUC4lNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHyGkpNdkapf6zsfaNErJLXdKqQIunAAIjBgACbuKISGYPA1k-z5g7NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHyWkpNdkSAg7DwzGi6fbPsUZULbUXAAIkBgACbuKISBWPBQtKHZtZNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHymkpNdlIP3hhjrcnQ-mrL_v08Dx0AAIlBgACbuKISP7IQZR1rUTuNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 10-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIHzGkpNhn5scu80zSseH3Z_TkCV3XWAAIGBwACbuKISOe8vnU_Wz5HNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHzWkpNhnXpuKKjms0nGDC3_9nv9sxAAIUBwACbuKISHlbYIwoQGWRNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHzmkpNhl4p7BpmoQHHkNNSiVN_kufAAIHBwACbuKISKb5eLIizq11NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIHz2kpNhlW2Uje-fZUjbFhyOALAzUJAAIMBwACbuKISMViMU9XX6dTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH0GkpNhm-5YzNZEFGjHJ-q_KPEy8RAAINBwACbuKISCk2PHHOXbVlNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH0WkpNhlzNa9pMJsUbF0dDEzJ7x7dAAIJBwACbuKISMH32Gj-TQSxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH0mkpNhmMAdJAMMeYqmS2wTbjwBODAAIOBwACbuKISC2bxWPWoFa0NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH02kpNhmEnVMoqjQDv5qH1chN1ZbNAAIKBwACbuKISBwbkHJ_TbpQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH1GkpNhmQluZcqL5EgD1VItUtt_bwAAIPBwACbuKISHzMfJ9Vm5avNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH1WkpNhmKaDJ5Z7UWWt9QtAdAWlsFAAILBwACbuKISJ_FxsXX2ypmNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH1mkpNhkbc_GurkpV8Yl2WWDj7aD0AAIQBwACbuKISDjbgwxEBLVSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH12kpNhmWI3ZUoPTM1_tIbpeRh2CXAAIRBwACbuKISEMPQNO_7Bz7NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH2GkpNhluRj86pTxBSIlDaizpHcB2AAISBwACbuKISNI31t6sij4eNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH2WkpNhkP547wvy_0QcPI35MN24ZPAAIVBwACbuKISLdMAT7Xoy8_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH2mkpNhn_26VMzTUKfIh647g80N1ZAAIXBwACbuKISOwjFc6YLzgTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH22kpNhmO5Zt7JdAeUM9f-yKVhEnWAAIYBwACbuKISODGSZ_eOiFdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH3GkpNhlYOkU43bul3ztGj3YMCgNwAAIIBwACbuKISDm-IBcKdzgLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH3WkpNhnYJ0pIn8CknRmptHxDKE-5AAIZBwACbuKISAI3rMisOLTfNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH3mkpNhk7n1q1yM702loVPgJ00K3KAAIWBwACbuKISL-0pCCvwtckNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📙 11-sinf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIH4GkpNlD7rMk1GAGdK4qRvvKir1fzAAKlBAACziPBSJ3XhSs2kDklNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH4WkpNlDfarz5BbQMg422i6Mh6OyIAAKnBAACziPBSFLq1jaYbAhrNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH4mkpNlDsNnDR1rcnnqxNhZJEpAGVAAKoBAACziPBSLu1wmp9CjcNNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH42kpNlC7Sz9Syt9dd36I5F59KariAAKpBAACziPBSJhg8jp2F4GvNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH5GkpNlBEVMVnvVgy5RjPj5MHO3z-AAL-BAACGsLJSH9UUJZ7NQ2PNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH5WkpNlDOMujLrWpheFfogB1BObI6AAL_BAACGsLJSIqz1_13yo_WNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH5mkpNlDdUQxWT22jjUX1sNtr8in_AALEBQACziPJSNArFUdsO4SSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH52kpNlAstd3-QU_rZIUv1Tz3W2cBAALDBQAC8aDASEKmTVG2Qh3YNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH6GkpNlB_pH3F9bmKTVu8XBm-1oc4AALNBQACziPJSHGP-MugwoyQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH6WkpNlBCPcpIVMXX4RAUumKRIExcAAIJBQACGsLJSAzCGVhewbUmNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH6mkpNlClo40gRaq3B0S--RGeoJ1uAALPBQACziPJSOiEv_rQvxExNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH62kpNlApmatSaevQRO4K4m0qeuI2AALRBQACziPJSGfinhmyNoe6NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH7GkpNlBfF_rk2_2ac-mrB-jbfDVFAALTBQACziPJSN29G6ANj2WQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH7WkpNlB5G0KazMyNhivg5RrW4opEAALUBQACziPJSGufgrZF-wfuNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIH7mkpNlDAR-sa2Ec19qx_mDa4YVo2AALVBQAC8aDASCl_pAX1URG-NgQ", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🗂 Pdf lug'atlar")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAII0mkpSmEcz0tjmH83yEpcTvXYXz6HAAJ3AQAC9DKIR_iKy4XFhFtpNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII02kpSmHt8vVgbV4wQAsur9hyO6DgAAI7AgACmbmJS68wE1OLeJMpNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII1GkpSmGLonDL0l1-qWgPlBNDsuIgAAJEAwACoJSJS9VU0sfGc2CJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII1WkpSmG0CfYsDODve2lHq-yDKzZxAAI9AgACmbmJS3Vu0KyPpQAB2TYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAII1mkpSmFOqwY1ZgVKlB5XeiCt_Ll2AAI-AgACmbmJSzV4BbmOEntONgQ", "type": "document"},
        {"id": "BQACAgEAAxkBAAII12kpSmHVg9Hnx7rad-fkAhZdKCNHAAKmAAPwF4hH6BS6duarOnk2BA", "type": "document"},
        {"id": "BQACAgEAAxkBAAII2GkpSmFIM6BNUr-PblsXXVOhpLHvAAJzAAOyUhFEpPRKC1VOil42BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📲 Apk lug'atlar")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAII2mkpSp3dLx9PfdhsaU8qdm67X2WyAAIeAQACJ1apR9jAju75AcO1NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII22kpSp2CRKgzWiOhyiFsc463ZPBBAAI6AgACmbmJSwX7VRJr-AlDNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII3GkpSp2lhYTClanvKNY8KHmK8uZKAAI4AgACmbmJS9iXqZtykD3PNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII3WkpSp2ujvWV2lq_Dz9xsBdrQqXgAAI8AgACmbmJS7F32rvwAU0wNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII3mkpSp1EW0hyo4dctTupeR5jlRNhAAI_AgACmbmJS4tlmYDBj_rWNgQ", "type": "document"},
        {"id": "BQACAgEAAxkBAAII32kpSp0r-aa20aRuS1PKzR5A1c3DAAJ1AQAC9DKIR9ZIRff5sfMDNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII4GkpSp1AUZaYvICRSrt1xzDwlYnCAAJCAgACmbmJS-CypnZEfIA2NgQ", "type": "document"},
        {"id": "BQACAgEAAxkBAAII4WkpSp04G8pUxd9kvBL-u8euLxdqAAJwAAOyUhFE3ElV3E84vTs2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🌐 Google tarjimon")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAII62kpSxVQSUshGZah_U9GUvplAAF-ZgACewEAAvQyiEda7qqBXKJTEjYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Erkin Vohidov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAII7WkpS0oL21JqzL4OA5IW3L0XYePCAAJ7BwACajZhSj2G2pd7xwz4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII7mkpS0revws8Ga437TIVCbcJHsHwAAIRAwACyKPhSoOZDcFD0P7LNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII72kpS0oeiirRwBZU4lCGz_PjTYHWAAISAwACyKPhSn4hGT_ELpPLNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII8GkpS0o-m4iaAZ0esNoxSgMFSS3qAAITAwACyKPhShg5OzA1a7UJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII8WkpS0pT78R6Lm_P8WvIg3jtdE0rAAJoBQACM8B5SUp8OS-_84XzNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII8mkpS0rmET-0WVKyBpoWyfKu871sAALCAgAC8q4AAUtoCpr_NvZq6DYE", "type": "document"},
        {"id": "BQACAgQAAxkBAAII82kpS0qjKbb3MLaC05DFBVByRDZXAALmAQACeNpxUGLdYMFqN8WANgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAII9GkpS0rkpI2ri9Q-GhIutebeBYlNAALnAQACeNpxUGlc8Vb2rdBUNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAII9WkpS0ogQGrYxMPH14FJkAIi5NLKAALoAQACeNpxUGc1kQ6ZcveKNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAII9mkpS0oicLZDvEvINytaBSuenochAALpAQACeNpxUJjadCaA59nyNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAII92kpS0p5Yzro6Y8fRz9lOmr66ofQAALuAQACeNpxUP1SFEdpJBLGNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAII-GkpS0pzfriRSC5zSuMKgqfFcRFOAAL6AAN0FohQ0GK6gLf2i9I2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAII-WkpS0o8w_EIetkcwOPz3nz9rcwZAAL5AAN0FohQnDA2s46MV1c2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAII-mkpS0p0JMqDi355zW3ni3HRImqnAAIEAAN0FpBQ8wJwnmnOzNk2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAII-2kpS0qgkVE03_qJ5PXfctAQ5fhKAALwAQACeNpxUMqD9jbGgiIpNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAII_GkpS0qKOlJmaRxSg_vU2Fd_ES8eAALvAQACeNpxUHrTexNyV4jzNgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Abdulla Oripov")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAII_mkpS4Q6rOeUe76ocsdjF5EOBTTHAAKmAQACGMtRSa_6owRP1TGrNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAII_2kpS4QQlkCOm4ufPnVnFm1Kl0nUAALeAAPQ0UFJxJ81N1RhrFA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJAAFpKUuE075MoflMbCFp6x3BNy-u3gACtAUAAjfiAUnqkQTFbtQfXjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJAWkpS4SKk_6DsBVIKayR96tFwo6XAAICAwAC9JE4SPuyPZbkXyupNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJAmkpS4QjPwABLAgxCa-cP43g9lLofAACwAIAAinDeEr6BAYZ2RqqvzYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Rauf Parfi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAIJBmkpS7_1tIaQtlwv-jt7KrOXISs3AAJAAwACbHaZR5zHxaeCoikdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJB2kpS7_zEXGGPqbpTX7xBftHT_DTAAJcAAPhgrBLTumD5ecn20s2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJCGkpS79bYiX904Bjst4HjNlrrWEbAALkAAPLzywNGZuKHaQzD1s2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJCWkpS7_AX9XPNJUUpwJ54Irzg3a5AALcAgACeNpxUEOCabL1jhCQNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJCmkpS7-gR0HFJj_UXciBZlFeyGkQAALeAgACeNpxUOmvFdHaA7wGNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJC2kpS79gOQ8oRd0CGPPc-oqzBuWIAALdAgACeNpxULnCem8m5TJfNgQ", "type": "document"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Shavkat Rahmon")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJDWkpS_pzOOiOhgHZwS7ZQmSPOevmAAJXBAACgQlBSlQt6z16MGN3NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="👤 Muhammad Yusuf")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgEAAxkBAAIJD2kpTDbOWDpJ1VBOLCq0MB4BHgh7AAKiAANFEGhFyNKCUlgs6s82BA", "type": "document"},
        {"id": "BQACAgEAAxkBAAIJEGkpTDY8Y8bU-tyxkiDQ_JyipDclAAKhAANFEGhFtKc7hI5IhVI2BA", "type": "document"},
        {"id": "BQACAgEAAxkBAAIJEWkpTDaKjbRn6Z86KGD7sP1tj68nAAKNAAPVRmhFzAP-kFS7iFY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJEmkpTDbZi90iJCy9mdCIz2zqwjNOAAIwCAAC5ymoSxgdwUYsaAw9NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJE2kpTDZBpeUP5r3kmfk60QAB6RRS1QAClwIAAnjacVARBRPHEPujpjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJFGkpTDbxmiIM0iCjUMtorW-QjzcbAAIVAwACgb4QSvgP-DN1FKd7NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJFWkpTDYQSvcV0wW3AXFE3PfdHDzeAAKWAgACeNpxUF_H_VpGDW1ENgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJFmkpTDY9fYgxs3IzqnPIQb-3I4tpAAKeAgACeNpxUDrBl3UXN9MMNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJF2kpTDZzOM_pu-W37ogOJ1ZW7i6VAAKVAgACeNpxUGA1Nr1xtWctNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJGGkpTDYVJufX7KnnTZI2wSnRrr4JAALhAAPQ0UFJ7GCIMUNHjt82BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJGWkpTDZv9alSHwjWh7ap_IiXHKo9AAKZAgACeNpxUN3uogxjIv5QNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJGmkpTDYoKBxLD7IrLSTqxn2H_8hkAAKcAgACeNpxUCqaBDFH_PEvNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJG2kpTDbDRjmuREu_iqZN3w3Mh4hZAAKdAgACeNpxUKeWNob2HnNENgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJHGkpTDbFAAFq8GQ704_49KlBXSwqdgACQwMAAmCkMEtGw1xkMrQzMjYE", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📜 Alisher Navoiy asarlari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIJHmkpTbtSLtoDNXHhYYIeyUK14zpOAAJ_AQACeNpxUEaVGzDsfA_FNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJH2kpTbttmiZwWBJZweURQ2bMSgToAAJXBQACeOg5SbJ9TFOdA0_hNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJIGkpTbsJJU8oAVmf04XfhxOjs6ANAALxAgACdzwgS72dVqGsRtwiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJIWkpTbuaAVF88hOm1exEVvqtqanNAAI9AwACNNcpSnx5U2yo0US4NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJImkpTbuvsNY-qbWSNoaIpCoAAfxSvQACjAEAAnjacVDb9IzkoDV8BTYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJI2kpTbsSqOgRy2oNe5aDN3eCYYpIAAIMAQACPQjwSwJCUOHFvDi2NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJJGkpTbsLlusRDKaUH4XzdRgk87lKAAKGAQACeNpxUBmhq01DKRhgNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJJWkpTbuY6i-e-oRZ8EREh0ed5XCHAAKKAQACeNpxULOzw4AqpvujNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJJmkpTbtjsmgAAXgRA4vRWcPN6V4RggACCgADXzOqDm-xWUq4cc_DNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJJ2kpTbtUm9E9wtYu84uvMKme9X3lAAIcAANfM6oOwVvIhTHcIp82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJKGkpTbuW-J7N32l32TermxX0l-KnAAILAANfM6oOBsW1SnOap4s2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJKWkpTbsHVZaYWRjavWad66xz_NtRAAIMAANfM6oO_Jr5YIzfKgABNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJKmkpTbuAJoLgW27ypQjPmU6Zr6f3AAINAANfM6oOiLsgh0BtU9Q2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJK2kpTbsJcmKsjbOcqyZWKkCzapm3AAIOAANfM6oOipX9QEqdKzQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJLGkpTbvgJ8Iki1M62EL0CXnvRxgOAAIPAANfM6oOSeZhYdKF3_I2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJLWkpTbuVVGz9xEON9flJ3xr0lzSxAAIQAANfM6oOJrnWgXkX1y02BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJLmkpTbveGFt1gxqhWsHba5GslI21AAIRAANfM6oOCJQOBePyZaI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJL2kpTbtwMcjQX7hIvJB-wmiWHh7tAAISAANfM6oO24vrJoD3hXA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJMGkpTbuu0tbjGTaCz2yehD9zd-_eAAITAANfM6oOXlaRLcAciJo2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJMWkpTbvXIrL_nzlKstHZpWScKK6DAAIUAANfM6oOFBODOm23SeQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJMmkpTbvySbgVFCjQ_ckBtn2FCHHNAAIVAANfM6oOdjQa-lh5snI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJM2kpTbteQAiOMuOhgIv_-3EJye-UAAIWAANfM6oOacgH8JuelPM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJNGkpTbt6CW4K-DU0AxsKLqSAWOCfAAIXAANfM6oOfBj-MxDF6qU2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJNWkpTbuHOdf_J-oNJ6GvdTd6W4ouAAIYAANfM6oOGuOI0U_vL242BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJNmkpTbs1bhxHvxeLB_ZY3qDnTef1AAIZAANfM6oO4ue3XgLhVMQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJN2kpTbvbHDQa-EdHBd0Qkg9kmsCnAAIaAANfM6oOL92XSGOGaiY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJOGkpTbuyiKjKmWF2DXCKuJyG6ai5AAIeAANfM6oOy4fLOv36xKw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJOWkpTbtLj1uIxPuUVuqr-QfMBut8AAIbAANfM6oOg9opM_ED7mM2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📜O'zbekiston Milliy Ensiklopediyasi")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJPWkpTkCJYj0BhGfm5bwtTzHNhReqAAL9AgAClBwxS33G0gS_fGwdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJPmkpTkD6KD0fsySkwyLR5fSgz7PNAAIwAwAC7IEpS1zqK8RD3GN8NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJP2kpTkCzhH5LjhueGAL4xloIBSTdAAIxAwAC7IEpSyOsJN3eyp7_NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJQGkpTkD8MNkPOW0LcsQmYx3TJbnKAAIzAwAC7IEpSwNswQwj3NucNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJQWkpTkB6f2LfSotFC4J0CSinZU0-AAI0AwAC7IEpS6v5a-_YCAABgzYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJQmkpTkAwB70w574asw2CVPk91FgkAAI1AwAC7IEpS4-0BBoUkRLcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJQ2kpTkDu_s5ZDaQI6rBncbm7m1gSAALBAgAC7IExS7iiHH_0oRY4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJRGkpTkC6nB9FW2qVTGi7CiZBfm-_AALCAgAC7IExS2Dt4z-h6tg6NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJRWkpTkD4AhweB1quc9uoYm41rq76AALDAgAC7IExSxlyzhb32coeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJRmkpTkD6mqJ4B4yTOB3xNRj8f9zLAALEAgAC7IExSwABf59yuRqY3DYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJR2kpTkBecV4mOuCEpZc_9F7-YiEaAALFAgAC7IExS0icCEFKZgdxNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJSGkpTkCXs2LdZ-EiMntrKpV7UKJEAALGAgAC7IExSwJyuD6QiBvoNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJSWkpTkAsRofFMEPp_8HCuKGvmPy8AALHAgAC7IExS3K9V-NJVR3qNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJSmkpTkABoX19hWqVhs6-yfugNaRcAALIAgAC7IExSylhkG6fb8EUNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJS2kpTkABHgnn-rZkwwcYJ1J0AAEirwACyQIAAuyBMUtkRhL9NpfbhjYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJTGkpTkAQPaeVPj0gy36Qvzp2XuFWAALKAgAC7IExS0y1pvZyGnJJNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJTWkpTkCIktG_l4dlu4_tUjCveii-AALLAgAC7IExS1_PLhsPOWppNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJTmkpTkDCMoPtmnP6DcjqnRfPxV_5AALMAgAC7IExS3velvh4c0xQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJT2kpTkADzuSAxwq5Il2xOemcKzPCAALNAgAC7IExSxzn9Txz8b-rNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJUGkpTkBBcB68ot3EghRzPoTvPzAlAALOAgAC7IExS6Uc7iPEyAHQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJUWkpTkDJ7uSPypuFiAABBkvfgGz-QwACzwIAAuyBMUsoNtBaruERVDYE", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJUmkpTkA2_ZUm3EQ6oBy4aazyJLxOAALSAgAC7IExS_r4rHOoWPBHNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJU2kpTkD_jdGvfCO0hF1zqzy0VP6kAALTAgAC7IExSx-K0az-ulbSNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJVGkpTkDZCd_zoq60GpZt-wrguJ6LAALUAgAC7IExS8xWNZwHqDgINgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJVWkpTkA-WJLLTL6KvrwVNJmBV1-rAALVAgAC7IExS8y7C3lvOM4yNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJVmkpTkCRqGJCYOgaubnu9ZK_U5yHAALWAgAC7IExS4NTVbqNrmJTNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJV2kpTkAMGFf6fCj7WIXmeLPSla28AALXAgAC7IExSxBR8RofrRZiNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJWGkpTkAZu11a7wxaouXP2xzAeQI3AALYAgAC7IExS1WgQ1QqNyVeNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJWWkpTkAtFcupxVtcF8G7oqDEpVQxAALaAgAC7IExS3UR-WKYvhBsNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJWmkpTkDWzg23VAlxOqNm_00e9Ed7AALbAgAC7IExS3-MB51ZXMi4NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJW2kpTkCe4A9lk1TAIYhpVyxJ3l1kAALcAgAC7IExS1kFNJrlvLBDNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJXGkpTkCiECQ5daietU_eFg3YY1IUAALdAgAC7IExS-AbRcZr6brdNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJXWkpTkCXBZ8S9BIn0v7x9z-N4YJ4AALeAgAC7IExSy_FTrgtOurcNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJXmkpTkBSZd2canpyeW0-4ZCudcEjAALfAgAC7IExS1nShZ1lLp2GNgQ", "type": "document"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📋 O'zbek tilining izohli lug'atlari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJYGkpTtztiYz0ndgd4eJiECy6HzmQAAKnAANfM6oOGnaE9_ESo8g2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJYWkpTtw2ZGkMAua8mcnF9IaFhsRzAAKoAANfM6oOGgNlUptvG3c2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJYmkpTtwpBSLJn-GqZay5YdVf4LQqAAKqAANfM6oOm_zmL31IAgg2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJY2kpTtwCHCT13G4PRTzXT6Wtd1uQAAKrAANfM6oO5t6JrwQ2Sgk2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJZGkpTtzcyawJTDFZM9QGAAFs7rR_TQACrAADXzOqDsK3noW6DlknNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJZWkpTtzi3jvINe6vxQ58ydDdJxSpAAKtAANfM6oOUgmqOYkpoWU2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJZmkpTtxAz-EwUmKoDwicetjBfsT2AAKuAANfM6oOSkKRgGMaETQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJZ2kpTtwD2ayTacQBiWsrXl324lyvAAKvAANfM6oOEfMvI_kp16w2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJaGkpTtyhm13fxkmWXqsHyr7Z6Yi6AAKwAANfM6oO3c5tajCZHes2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJaWkpTtzbDRzJ0bHxWDtvK5uzSjpEAAKxAANfM6oOX_yPZR31FR02BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJamkpTtwjv80_ZtAuOd_Krc7c00c0AAKyAANfM6oOE7rUeNZXPzE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJa2kpTtyJ9LDO8Ar_JiBd6Q8TkOU5AAKzAANfM6oOgk9DD2AEakM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJbGkpTtzTuI_7oyH7CdC-b_zMvvWoAAK0AANfM6oOKP62hvFqyEM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJbWkpTtyJZ7hGupHCVH8HMGEhAAGLrQACtQADXzOqDu1AjYBlV_EQNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJbmkpTtxux11iVcjz1K4IYjR-GI6xAAK2AANfM6oOEBFryBaNtzc2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJb2kpTtyCuM-Gw669W2ko3S5vAygWAAK3AANfM6oODZ5yV8YyFGE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJcGkpTtxG9f8QpAG6v0Iueol9TUCRAAK4AANfM6oOt-_5DceBJZQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJcWkpTtxUrZT5YYLXQtGCmCXDrjkEAAK5AANfM6oOvyhZWHphLQY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJcmkpTtzkVWGbZsuKgDefrbavulYDAAK6AANfM6oO0qCmLaE7Cn02BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJc2kpTtzzzN0Op0kENoqslbG6x7IiAAK7AANfM6oO10o8l_aXyos2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJdGkpTtxz_b9qs0_4n_C1vArwHnVdAAK8AANfM6oO2_BSoky4tdw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJdWkpTtzC5wztfy_SM0vEW1XWvUmcAAK-AANfM6oO2D1BwoTk2-w2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJdmkpTtxPN8101rmN6cScEf78KYqDAAK_AANfM6oOOjQD2qY2AWI2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJd2kpTtwOtV2F1VQ9Bdmqn-Z3ciMBAALAAANfM6oO4cDBPaqXRg82BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJeGkpTty4RetJDbBTIKUOciRgWDwUAALBAANfM6oOXT3-WehLaJc2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJeWkpTtwMySyhMjoPUKFAEB7iGBEkAALCAANfM6oO4l2aULJaOMs2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJemkpTtzZ59Bb6Uf1W3y1gBN9WSVhAALDAANfM6oOt407aFLlmWU2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJe2kpTtykrAzWPMhpoNLHh37Q4Nc2AALEAANfM6oOXQx9wDYMZOQ2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJfGkpTtyvGJH579hj9LYgc9Z0uWRAAALFAANfM6oOxflmKTnSOOk2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJfWkpTtykM86zMLvAxaL1cicN3VQoAALGAANfM6oO4z1jtRMp0SY2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJfmkpTtznS-NA1HPhLyraBX3gazTZAALHAANfM6oO7g7Sbiaa0hQ2BA", "type": "document"},

    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="🔍 O'zbek tilining imlo lug'ati")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJgGkpTyqLAk0roqZDUE1HRHcRBEHrAAKpBgACgX9JS4g8V-h_I-5eNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJgWkpTyowb9ZsnRynwXOcTystNm2RAALyBQACqS6wSrxnQ3Pa603lNgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJgmkpTyrw6FFjRmKeEnXaU4SwoZdDAAJTAQACmg4QSLSVmytJj4p2NgQ", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJg2kpTyrdTNdapsGbhcZt1fcoImJXAAJCBAAC5o_xSjbRD0IgpUe7NgQ", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Islom Karimov asarlari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIJhWkpT3LyavjTTXKnlFCQL1TO2D_QAAIEAAN42nFQlIUm7v-K_jI2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJhmkpT3L-PavME9x94o8e2Hl4JCD9AAIFAAN42nFQNJxWyu1mJkI2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJh2kpT3Irev4_OpvAG1RE03h5xejTAAIGAAN42nFQfXmHXb4lNcE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJiGkpT3KtS-8fN4uXPL_0E_zjROc6AAIHAAN42nFQ36vDElu-9WM2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJiWkpT3L64ILkQgtQh4VNLE34EJ0qAAIIAAN42nFQpoSSzAJud0M2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJimkpT3JSPe8brhjYlEHc5VF73mjWAAIJAAN42nFQGhaf_Xu4uDE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJi2kpT3LGuEl6UbZqo-7f99gQtJeqAAIKAAN42nFQFv-RZ8q3uxo2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJjGkpT3KlWZA3HMYkAAFeN73ZznxeFAACCwADeNpxUGMo_sWCNn-2NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJjWkpT3KqQDsMBecS6xyOhu09sxBvAAIMAAN42nFQ83MKUNBzJvE2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJjmkpT3IPIMt-p-pQFBMYhPUDYGNwAAINAAN42nFQvDQAAePqCqFaNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJj2kpT3Jjn-uSabv_LDIbTA-Xm5gzAAIOAAN42nFQnaQn6lLoY6Y2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJkGkpT3JRKQMAAaCj0esd_-RqTNA73QACDwADeNpxUNFp68kq0cvvNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJkWkpT3Ib0xzX1Fw5KeimgEuZQQkjAAIQAAN42nFQ7u91he-1Xec2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJkmkpT3LYPDpK2iO3MbhPnBhn09EQAAIRAAN42nFQwQRJlJutLOk2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJk2kpT3JJDepJjojcnTUrPuEO4NKZAAISAAN42nFQrUBJTXNPsmI2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJlGkpT3JJW87NtDd7JfgknTWKNrChAAITAAN42nFQxX3krU5c_e42BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJlWkpT3JSRBIPRmSKOX_gQFmZoiC7AAIUAAN42nFQkA93-1HnyQc2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJlmkpT3Klv9HtvM9Uf3MX2ETgQYEOAAIVAAN42nFQNrO0UpxKfNc2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJl2kpT3JvUphJ0uPJxTrRxk9dvOQEAAIWAAN42nFQ3T3GwsguPt02BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJmGkpT3KiKpc_IXm5QOl_OZ2LDe5tAAIXAAN42nFQXZH3yZ-Xrns2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJmWkpT3KL-j62fLnYttXL4RjH_HbAAAIYAAN42nFQAAGPVilEMibzNgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJmmkpT3KQJ6GdMu4zUQ4W1QGWNN0-AAIZAAN42nFQH-pY3acsolw2BA", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJm2kpT3I8HXuIHAT2flnG1UFpVEMDAAIaAAN42nFQQfT-UtLb40A2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="Shavkat Mirziyoyev asarlari")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJnWkpT66_0cUabtXU60ilXDyWXixxAAJEAAMN0-hIEXoVeNLtILc2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJnmkpT65u_hG7VDIwMWC0Ju57HpCHAAICAAMN0_BID4TBAf1q--A2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJn2kpT64HOlWFBIb99AjwfvN7L-ebAAJHAAMN0-hIurgRQ1DD4lA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJoGkpT67DplaxGm1V4aKXDetTPaASAAJGAAMN0-hIwxsalpcZweM2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJoWkpT67KcfwXFvmbXQptstsrBHhNAAICAAPKcXFKEd9W5y3BRxs2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📒 Pdf kitoblar uchun")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJo2kpUAv5TwlcT6fR3GzvfIH6rz0pAAKkAAPMOSsEsZ7NSBC7VkE2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJpGkpUAv3TDAWblKMTnREV0EV9_JbAAKlAAPMOSsEJ43RpK2mxbo2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJpWkpUAveP3fQCDtBnsz0hgKNBXneAAKmAAPMOSsE83tvoOrlP042BA", "type": "document"},
        {"id": "BQACAgUAAxkBAAIJpmkpUAvmO4SXmUCGwTJFF84IAAFAVgACAQADyez4VQbjRshe6F6YNgQ", "type": "document"},
        {"id": "BQACAgUAAxkBAAIJp2kpUAsE8xJjBSRPZGQhIf3nnta5AAICAAPJ7PhVAZK-taNcOuA2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJqGkpUAvUwWjWxQcS8TIQcfx9cKrlAAI1AAOmT9BIqHMIUPfpfdY2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📒 Djvu kitoblar uchun")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJo2kpUAv5TwlcT6fR3GzvfIH6rz0pAAKkAAPMOSsEsZ7NSBC7VkE2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📒 Epub kitoblar uchun")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgIAAxkBAAIJrGkpUGn5b8_PtX6b01tyjgf6l5C2AAIVAAPUZLhJVNKZl-Etidw2BA", "type": "document"},
        {"id": "BQACAgIAAxkBAAIJrWkpUGm5bsQ2HoCEQE68rRPCgEqaAAIaAAPUZLhJQ5HRmUmhlhk2BA", "type": "document"},
    ]

    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])
@dp.message_handler(text="📒 Zip kitoblar uchun")
async def qaytish(message: types.Message):
    fayllar = [
        {"id": "BQACAgQAAxkBAAIJr2kpUJ9r86tsxnXpw322r8aiGGBZAAJMCQACdtd5UJImxHW-ib_1NgQ", "type": "document"},
        {"id": "BQACAgQAAxkBAAIJsGkpUJ_1yhV70wXRgWBxNDjUAeH0AAJNCQACdtd5UPg-52WjaowpNgQ", "type": "document"},
    ]
    for f in fayllar:
        if f["type"] == "document":
            await message.answer_document(document=f["id"])
        elif f["type"] == "audio":
            await message.answer_audio(audio=f["id"])
        elif f["type"] == "video":
            await message.answer_video(video=f["id"])

@dp.message_handler(text="Done")
async def answer(message: types.Message):
    text1="Tayyor!"
    text2="Taklifingiz uchun rahmat"
    await message.answer(text1)
    await message.answer(text2)
@dp.message_handler(text="⭐️⭐️⭐️⭐️⭐️ | A'lo")
async def answer(message: types.Message):
    text="Qoldirgan bahoyingiz uchun tashakkur😊"
    await message.answer(text)
@dp.message_handler(text="⭐️⭐️⭐️⭐️ | Yaxshi")
async def answer(message: types.Message):
    text="Qoldirgan bahoyingiz uchun tashakkur😊"
    await message.answer(text)
@dp.message_handler(text="⭐️⭐️⭐️ | O'rtacha")
async def answer(message: types.Message):
    text="Qoldirgan bahoyingiz uchun tashakkur😊"
    await message.answer(text)
@dp.message_handler(text="⭐️⭐️ | Qoniqarli")
async def answer(message: types.Message):
    text="Qoldirgan bahoyingiz uchun tashakkur😊"
    await message.answer(text)
@dp.message_handler(text="⭐️ | Qoniqarsiz")
async def answer(message: types.Message):
    text="Qoldirgan bahoyingiz uchun tashakkur😊"
    await message.answer(text)
@dp.message_handler(text="🧑‍💻 Dasturchi")
async def send_photo(message: types.Message):
    text='''Dasturchi:
Hakimov Humoyun
Username:
@humoyunhakimov
E-mail:
Hakimov_Humoyun@icloud.com
Telefon raqam:
+99909470207
'''
    await message.answer(text)