"""
Пакет FSM-станів бота Kra4ka.

FSM (Finite State Machine) використовується для ведення
багатокрокових діалогів з користувачем.

Приклад визначення станів:

    from aiogram.fsm.state import State, StatesGroup

    class FeedbackForm(StatesGroup):
        waiting_for_text = State()
        waiting_for_rating = State()
        confirm = State()

Використання в обробнику:

    @router.callback_query(F.data == "feedback:start")
    async def start_feedback(callback: CallbackQuery, state: FSMContext):
        await state.set_state(FeedbackForm.waiting_for_text)
        await callback.message.edit_text("Напишіть ваш відгук:")
        await callback.answer()

    @router.message(FeedbackForm.waiting_for_text)
    async def process_text(message: Message, state: FSMContext):
        await state.update_data(text=message.text)
        await state.set_state(FeedbackForm.waiting_for_rating)
        await message.answer("Оцініть від 1 до 5:", reply_markup=rating_kb())
"""
