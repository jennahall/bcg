import asyncio
import aiohttp

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
)

from lib.constants import OPENAI_API_KEY, OPENAI_ORGANIZATION_ID

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {OPENAI_API_KEY}",
    "OpenAI-Organization": OPENAI_ORGANIZATION_ID,
}


@retry(
    wait=wait_exponential(min=1, max=60),
    stop=stop_after_attempt(10),
    before_sleep=print,
    retry_error_callback=lambda _: None)
async def get_completion(content, session, semaphore):
    async with semaphore:
        async with session.post("https://api.openai.com/v1/chat/completions", headers=headers, json={
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": content}],
            "temperature": 0
        }) as response:

            response_json = await response.json()
            return response_json["choices"][0]['message']["content"]


async def get_completion_list(content_list, max_parallel_calls, timeout):
    semaphore = asyncio.Semaphore(value=max_parallel_calls)

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(timeout)) as session:
        return await asyncio.gather(*[get_completion(content, session, semaphore) for content in content_list])
