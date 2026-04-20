import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

bot = Bot(token='8686645549:AAHB2r-5FVm_6NV-DQ0-ma2MJjmdVLfZOmI')
dp = Dispatcher()

main_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Menyu'),  KeyboardButton(text='Biz haqimizda')]
], resize_keyboard=True)

games_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🌯Lavashlar', callback_data='🌯Lavashlar')],
    [InlineKeyboardButton(text='🌯Original Katta Lavash', callback_data='🌯Original Katta Lavash'), InlineKeyboardButton(text='🌯Original Kichik Lavash', callback_data='🌯Original Kichik Lavash')],
    [InlineKeyboardButton(text='🌯Pishloqli Katta Lavash', callback_data='🌯Pishloqli Katta Lavash'),InlineKeyboardButton(text='🌯Pishloqli Kichik Lavash', callback_data='🌯Pishloqli Kichik Lavash')],  
    [InlineKeyboardButton(text='🌭Hot-doglar', callback_data='🌭Hot-doglar')],
    [InlineKeyboardButton(text='🌭Hot-dog', callback_data='🌭Hot-dog'), InlineKeyboardButton(text='🌭Pishloqli Hot-dog', callback_data='🌭Pishloqli Hot-dog')],
    [InlineKeyboardButton(text='🌭Shoxona Hot-dog', callback_data='🌭Shoxona Hot-dog')],
    [InlineKeyboardButton(text='🍕Pitsalar', callback_data='🍕Katta pitsalar')],
    [InlineKeyboardButton(text='🍕Assorti pitsalar', callback_data='🍕Assorti pitsalar'),InlineKeyboardButton(text='🍕Peperoni 35 sm', callback_data='🍕Peperoni 35 sm')],
    [InlineKeyboardButton(text='🍕Goshtli 35 sm', callback_data='🍕Goshtli 35 sm'),InlineKeyboardButton(text='🍕Qazili 35 sm', callback_data='🍕Qazili 35 sm')],   
    [InlineKeyboardButton(text='🍕Tovuqli 35 sm', callback_data='🍕Tovuqli 35 sm')],     
    [InlineKeyboardButton(text='🍾Ichimliklar', callback_data='🍾Ichimliklar')],
    [InlineKeyboardButton(text='🥤Pepsi', callback_data='🥤Pepsi'),InlineKeyboardButton(text='🥤Coca Cola', callback_data='🥤Coca Cola')],
    [InlineKeyboardButton(text='🍵Qora choy', callback_data='🍵Qora choy'),InlineKeyboardButton(text='🍵Kok choy', callback_data='🍵Kok choy')],
])

@dp.callback_query(F.data == '🌯Original Katta Lavash')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/aa44149a-db72-44ca-8749-18b7d87cb51e.png', caption="Original katta lavash\nNarxi:   37 000 so'm\nTavsif: Lavash xamiri, Oqtepa tomat sousi, donar goshti, pomidor, chips, mayonez.")

@dp.callback_query(F.data == '🌯Original Kichik Lavash')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/1b505b28-5e1b-47cb-8c7d-26d88fa8fd80.png', caption="Original kichik lavash\nNarxi:   32 000 so'm\nTavsif: Kichik lavash xamiri, Oqtepa tomat sousi, donar goshti, pomidor, chips, mayonez")

@dp.callback_query(F.data == '🌯Pishloqli Katta Lavash')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/a81aad0d-0e89-4ed5-a740-7b689ecf6805.png', caption="Pishloqli katta lavash\nNarxi:   40 000 so'm\nTavsif: Lavash xamiri, Oqtepa tomat sousi, donar go'shti, pomidor, chips, mayonez, pishloq")
    
@dp.callback_query(F.data == '🌯Pishloqli Kichik Lavash')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/b3eaeb30-499a-4dfa-8436-a94c7485c126.png', caption="Pishloqli kichik lavash\nNarxi:   35 000 so'm\nTavsif: Kichik lavash xamiri, Oqtepa tomat sousi, donar go'shti, pomidor, chips, mayonez, pishloq")
    
@dp.callback_query(F.data == '🌭Hot-dog')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/8a0ee504-017f-4709-b82c-93e633bc30e3.png', caption="Hot-dog\nNarxi:   19 000 so'm\nTavsif: Yumshoq bulochka, sosiska, bodring, pomidor, ketchup, mayonez, ikra")
    
@dp.callback_query(F.data == '🌭Pishloqli Hot-dog')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/ffa002c0-9b6e-4a70-b132-eb48e6e01916.png', caption="Pishloqli Hot-dog\nNarxi:   21 000 so'm\nTavsif: Yumshoq bulochka, sosiska, tuzlangan bodring, pomidor, aysberg salati va pishloq sousi")
    
@dp.callback_query(F.data == '🌭Shoxona Hot-dog')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/4f37807b-c5ac-44b6-a8e3-ed9a5f5108b7.png', caption="Shoxona Hot-dog\nNarxi:   28 000 so'm\nTavsif: Yumshoq bulochka, 2ta sosiska, tuzlangan bodring, pomidor, xalapenyo, pishloq sousi, pishloq va aysberg salati")

@dp.callback_query(F.data == '🍕Assorti pitsalar')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/ff05b2c4-1da1-4794-96dc-1ddea060fdd8.png', caption="Assorti pitsa\nNarxi:   115 000 so'm\nTavsif: Achchiq pepperoni, oq sous, zaytun, shampinyon, bulg'or qalampir, pomidor, dudlangan kurka, dudlangan kolbasa, mol go'shti, sosiska, Mozzarella va Akbel pishlog'i qo'shilgan eng mashhur pitsa")

@dp.callback_query(F.data == '🍕Peperoni 35 sm')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/a23a4e53-ef50-4469-ba1e-78d5c42bf8b7.png', caption="Pepperoni pitsa\nNarxi:   105 000 so'm\nTavsif: Amerika klassikasi pepperoni, maxsus tomat sousi Mozzarella va Akbel pishloqi.")

@dp.callback_query(F.data == '🍕Goshtli 35 sm')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/cd660565-3a44-41b3-8c78-4e4d6c2f4fa1.png', caption="Go'shtli pitsa\nNarxi:   125 000 so'm\nTavsif: Sergosht pitsa. Maxsus tomat sousi, tovuq go'shti, bulg'or qalampiri, mol go'shti, pomidor, Mozzarella va Akbel pishloqi.")

@dp.callback_query(F.data == '🍕Qazili 35 sm')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/87b8953c-a9bd-4ecd-9e65-46def964fd0f.png', caption="Qazili pitsa\nNarxi:   135 000 so'm\nTavsif: Qazi bo'lakchalari, maxsus tomat sousi, Brunsvik shirin piyoz halqalari, Mozzarella va Akbel pishloqi.")

@dp.callback_query(F.data == '🍕Tovuqli 35 sm')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/bb24ccbe-d62d-4cdb-9563-bc9419e2867b.png', caption="Tovuqli pitsa\nNarxi:   110 000 so'm\nTavsif: Yumshoq tovuq, maxsus tomat sousi, kurka go'shti, qo'ziqorin, zaytun, pishloq va oregano")

@dp.callback_query(F.data == '🥤Pepsi')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/8803b65a-bc3b-4fe2-9380-9b8999a7978c.png', caption="PET Pepsi 0.3 L\nNarxi:   10 000 so'm")

@dp.callback_query(F.data == '🥤Coca Cola')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS5FvnaByBtxO4fxqrzNMza4SdUa13PbdOvXg&s', caption="Coca Cola 0.33 L\nNarxi:   10 000 so'm")

@dp.callback_query(F.data == '🍵Qora choy')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/62e0c818-08a2-4f99-a505-6405ac472868.png', caption="Qora choy 0.3 L\nNarxi:   5 000 so'm")

@dp.callback_query(F.data == '')
async def pubg(callback:CallbackQuery):
    await callback.message.answer_photo(photo='https://cc.oqtepalavash.uz/api/image/c0840d99-fb5b-4dad-b1b9-a62cb6ec0c3f.png', caption="Qora choy 0.3 L\nNarxi:   5 000 so'm")

@dp.message(F.text == '/start')
async def start(message:Message):
    await message.answer('Botimizga xush kelibsiz.', reply_markup=main_keyboard)

@dp.message(F.text == 'Biz haqimizda')
async def malumot(message:Message):
    await message.answer(
        "Biz Ozbekiston bozorida 12 yildan beri faoliyat yuritamiz\n"
        "va bugungi kunda butun mamlakat boylab 50 dan ortiq\n"
        "filiallarimiz mavjud. Mazali va toyimli taomlar, qulay narxlar,\n"
        "tez yetkazib berish xizmatidan mamnun mijozlar yana va\n"
        "yana bizni tanlamoqda.\n"
        "\n"
        "Qaynoqqina va mazali lavashlarimiz, shaurmayu\n"
        "donerlarimiz, gamburger va pitsalarimizdan albatta tatib\n"
        "ko'rishingizni tavsiya qilamiz va buyurtmangizga tovuq\n"
        "go'shtidan yangiliklarimizni qo'shishni unutmang!"
    )

@dp.message(F.text =="Menyu")
async def turtsiy_paypoq1(message:Message):
   await message.answer('mana ishlat', reply_markup=games_keyboard)

async def main():
    print('Bot ishga tushdi...')
    await dp.start_polling(bot)

asyncio.run(main())
