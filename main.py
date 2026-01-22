import asyncio

from lib.chat_gpt import write_articles
from lib.constants import ArticleType, SOURCES_DIR, GUIDE_SOURCES_DIR, CITIES
from lib.data_util import get_filenames


def main():
    sources = get_filenames(SOURCES_DIR)
    guide_sources = get_filenames(GUIDE_SOURCES_DIR)
    if sources:
        print(f"Writing standard article from {SOURCES_DIR}")
        asyncio.run(write_articles(input_files=sources, article_type=ArticleType.STANDARD, max_parallel_calls=10, timeout=180))
    elif len(CITIES) > 0:
        print(f"Writing standard article from CITIES variable: {CITIES}")
        asyncio.run(write_articles(input_files=sources, article_type=ArticleType.STANDARD, max_parallel_calls=10, timeout=180))

    if guide_sources:
        print(f"Writing guide article from {GUIDE_SOURCES_DIR}")
        asyncio.run(write_articles(input_files=guide_sources, article_type=ArticleType.GUIDE, max_parallel_calls=10, timeout=180))


if __name__ == '__main__':
    main()
