import os

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from openai import AsyncClient
from openai.types.chat import ChatCompletionUserMessageParam



router = Router()


async def generators_response(prompt):

    client = AsyncClient(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv('AI_TOKEN'),
    )

    completion = await client.chat.completions.create(
        extra_body={},
        model="qwen/qwen3-4b:free",
        messages=[
            ChatCompletionUserMessageParam(
                role="user",
                content=prompt
            )
        ]
    )
    return completion.choices[0].message.content


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(text='Привет этот бот с искуственным интелектом! \n '
                              'Чем могу помочь?')

@router.message()
async def echo_handler(message: Message) -> None:
    try:
        response = await generators_response(message.text)
        await message.answer(text=response)
    except TypeError:
        await message.answer("Хорошая попытка")
