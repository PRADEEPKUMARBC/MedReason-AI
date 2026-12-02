
#!/usr/bin/env python3
"""
Download PubMed Central Open Access articles for RAG.
Uses NCBI Entrez API.
"""

import requests
import json
import time
import xml.etree.ElementTree as ET
from pathlib import Path


BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get_text(element, tag):
    """Extract text from an XML element."""
    for child in element.iter():
        if child.tag.split("}")[-1] == tag:
            return " ".join(" ".join(child.itertext()).split())
    return ""


def download_pmc_articles(
    num_articles=1000,
    query="diagnosis treatment clinical"
):
    print(f"📥 Downloading {num_articles} PMC articles...")
    print(f"   Query: {query}")

    session = requests.Session()
    session.headers.update({
        "User-Agent": "MedicalReasoningProject/1.0"
    })

    try:
        # Step 1: Search PMC
        search_url = BASE_URL + "esearch.fcgi"

        params = {
            "db": "pmc",
            "term": f"({query}) AND open access[filter]",
            "retmax": num_articles,
            "retmode": "json"
        }

        response = session.get(search_url, params=params, timeout=60)
        response.raise_for_status()

        search_data = response.json()
        ids = search_data["esearchresult"]["idlist"]

        print(f"✓ Found {len(ids)} PMC articles")

        if not ids:
            print("No articles found. Try another search query.")
            return []

        articles = []

        # Step 2: Fetch article XML in batches
        batch_size = 50

        for start in range(0, len(ids), batch_size):
            batch_ids = ids[start:start + batch_size]

            fetch_url = BASE_URL + "efetch.fcgi"

            params = {
                "db": "pmc",
                "id": ",".join(batch_ids),
                "retmode": "xml"
            }

            response = session.get(
                fetch_url,
                params=params,
                timeout=120
            )
            response.raise_for_status()

            root = ET.fromstring(response.content)

            for article in root.iter():
                if article.tag.split("}")[-1] != "article":
                    continue

                title = get_text(article, "article-title")
                abstract = get_text(article, "abstract")
                body = get_text(article, "body")

                pmcid = ""

                for item in article.iter():
                    if (
                        item.tag.split("}")[-1] == "article-id"
                        and item.attrib.get("pub-id-type") == "pmc"
                    ):
                        pmcid = "PMC" + "".join(item.itertext()).strip()
                        break

                if title:
                    articles.append({
                        "pmcid": pmcid,
                        "title": title,
                        "abstract": abstract,
                        "body": body
                    })

            print(
                f"✓ Processed {min(start + batch_size, len(ids))}"
                f"/{len(ids)} articles"
            )

            time.sleep(0.4)

        # Step 3: Save articles
        output_path = Path("data/raw/pmc")
        output_path.mkdir(parents=True, exist_ok=True)

        output_file = output_path / "articles.json"

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                articles,
                file,
                indent=2,
                ensure_ascii=False
            )

        print(f"\n✅ Downloaded {len(articles)} articles")
        print(f"✓ Saved to {output_file}")

        if articles:
            print("\n📋 Sample article:")
            print("Title:", articles[0]["title"])
            print("PMCID:", articles[0]["pmcid"])

        return articles

    except requests.RequestException as error:
        print(f"❌ Network/API error: {error}")
        return []

    except (ValueError, ET.ParseError, KeyError) as error:
        print(f"❌ Data processing error: {error}")
        return []


if __name__ == "__main__":
    download_pmc_articles(num_articles=1000)
