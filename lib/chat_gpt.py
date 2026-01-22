import os

import aiohttp
import asyncio
import datetime
import openpyxl
import pandas as pd

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
)

from lib.constants import OPENAI_API_KEY, OPENAI_ORGANIZATION_ID, \
    HEADERS, CITIES, create_metadata_columns, PROMPTS, ArticleType, GUIDE_SOURCES_DIR
from lib.data_util import get_data, combine_prompt_and_data
from lib.guide_constants import create_guide_metadata_columns, GUIDE_PROMPTS, GUIDE_HEADERS, OVERVIEW_PROMPT, \
    FIRST_OVERVIEW_PROMPT, SECOND_OVERVIEW_PROMPT, \
    THIRD_OVERVIEW_PROMPT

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
async def write_article(session, semaphore, article_type: ArticleType, city: str = None, input_file: str = None):
    if city is not None and input_file is not None and article_type is ArticleType.STANDARD:
        raise RuntimeError(f"Cannot specify both city and input_file - city:{city}, input_file: {input_file}")

    if article_type is ArticleType.STANDARD:
        article_contents = None
        if city:
            print(f"Generating article for city: {city}")
            article_contents = [await call_gpt(combine_prompt_and_data(prompt, article_type, city=city), session, semaphore) for prompt
                                in PROMPTS]
        if input_file:
            print(f"Generating article from data file: {input_file}")
            raw_data = get_data(f"spreadsheets/sources/{input_file}")
            article_contents = [await call_gpt(combine_prompt_and_data(prompt, article_type, data=str(raw_data)), session, semaphore) for prompt
                                in PROMPTS]
        if article_contents is None:
            raise ValueError("Unable to generate article contents")

        return "\n\n".join(article_contents)

    elif article_type is ArticleType.GUIDE:
        if not city:
            raise RuntimeError(f"Cannot write guide article for city with value {city}")
        if not input_file:
            raise RuntimeError(f"Cannot write guide article for input_file with value {input_file}")
        print(f"Generating guide article information for city: {city}")
        df = pd.read_excel(f"{GUIDE_SOURCES_DIR}/{input_file}").replace(float('nan'), None).to_dict("list")

        raw_data = {prompt: data for prompt, data in zip(GUIDE_PROMPTS, df[city])}
        article_data = dict()
        for prompt in GUIDE_PROMPTS:
            if prompt in raw_data and raw_data[prompt]:
                final_prompt = combine_prompt_and_data(prompt, article_type, data=str(raw_data[prompt]), city=city)
            else:
                final_prompt = combine_prompt_and_data(prompt, article_type, city=city)
            result = await call_gpt(final_prompt, session, semaphore)
            if prompt == OVERVIEW_PROMPT and result.count('\n') >= 2:
                first_overview, second_overview, third_overview = result.split('\n')
                article_data[FIRST_OVERVIEW_PROMPT] = first_overview
                article_data[SECOND_OVERVIEW_PROMPT] = second_overview
                article_data[THIRD_OVERVIEW_PROMPT] = third_overview
            else:
                article_data[prompt] = result
        return article_data


async def call_gpt(prompt, session, semaphore):
    async with semaphore:
        async with session.post("https://api.openai.com/v1/chat/completions", headers=headers, json={
            # "model": "gpt-4-0125-preview",
            "model": "gpt-3.5-turbo-1106",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0
        }) as response:

            response_json = await response.json()
            if response.ok:
                return response_json["choices"][0]['message']["content"]
            else:
                raise ValueError(response_json["error"]["message"])


async def write_articles(input_files, article_type: ArticleType, max_parallel_calls, timeout):
    # make the empty workbook


    semaphore = asyncio.Semaphore(value=max_parallel_calls)

    if article_type is ArticleType.STANDARD:
        output_workbook = openpyxl.Workbook()
        spreadsheet = output_workbook.active
        current_datetime = datetime.datetime.now().strftime("%m-%d-%Y_%H-%M-%S").replace(' ', '_')
        output_filename = f"ChatGPT_Articles_{current_datetime}.xlsx"
        output_location = f"spreadsheets/outputs/{output_filename}"

        # Generate article text
        if len(input_files) == 0:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(timeout)) as session:
                articles = await asyncio.gather(*[write_article(session, semaphore, article_type, city=city) for city in CITIES])
        else:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(timeout)) as session:
                articles = await asyncio.gather(*[write_article(session, semaphore, article_type, input_file=input_file) for input_file in input_files])

        # Create output spreadsheet
        spreadsheet.append(HEADERS)
        if len(input_files) == 0:
            for city, article in zip(CITIES, articles):
                num_data = article.count('<h2>')
                columns = create_metadata_columns(article, num_data, city=city)
                spreadsheet.append(columns)
        else:
            for input_file, article in zip(input_files, articles):
                num_data = openpyxl.load_workbook('spreadsheets/sources/' + input_file).active.max_row - 1
                columns = create_metadata_columns(article, num_data, input_file=input_file)
                spreadsheet.append(columns)

        output_workbook.save(output_location)
        df = pd.read_excel(output_location)
        df.to_csv(output_location.split(".")[0] + ".csv", index=False)
        os.remove(output_location)

    elif article_type is ArticleType.GUIDE:
        for input_file in input_files:
            output_workbook = openpyxl.Workbook()
            spreadsheet = output_workbook.active
            current_datetime = datetime.datetime.now().strftime("%m-%d-%Y_%H-%M-%S").replace(' ', '_')
            output_filename = f"ChatGPT_Guide_Articles_{current_datetime}.xlsx"
            output_location = f"spreadsheets/outputs/{output_filename}"

            neighborhoods = [neighborhood for neighborhood in pd.read_excel(f"{GUIDE_SOURCES_DIR}/{input_file}").columns[1:] if neighborhood != 'Unnamed: 0']
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(timeout)) as session:
                prompt_responses = await asyncio.gather(
                    *[write_article(session, semaphore, article_type, city=neighborhood, input_file=input_file) for neighborhood in neighborhoods]
                )

            # Create output spreadsheet
            spreadsheet.append(GUIDE_HEADERS)
            for neighborhood, prompt_response in zip(neighborhoods, prompt_responses):
                columns = create_guide_metadata_columns(input_file, neighborhood, prompt_response)
                spreadsheet.append(columns)

            output_workbook.save(output_location)
            df = pd.read_excel(output_location)
            df.to_csv(output_location.split(".")[0] + ".csv", index=False)

            os.remove(output_location)
