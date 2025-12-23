from input_processor import split_text
# from search_engine import search_web # Deprecated
from google_search_engine import search_google
from robots_checker import is_allowed
from scraper import extract_text
from text_cleaner import clean_text
from similarity_engine import similarity_score
from report_generator import generate_report

def run_plagiarism_check(user_text):
    sentences = split_text(user_text)
    total_sentences = len(sentences)
    results = []

    print(f"Processing {total_sentences} sentences...")

    for i, sentence in enumerate(sentences):
        print(f"Checking sentence {i+1}/{total_sentences}: {sentence[:30]}...")
        # Use new Google search
        urls = search_google(sentence, max_results=3)

        for url in urls:
            if not is_allowed(url):
                continue

            web_text = extract_text(url)
            if not web_text:
                continue

            clean_user = clean_text(sentence)
            clean_web = clean_text(web_text)

            score = similarity_score(clean_user, clean_web)

            if score > 40:  # increased threshold a bit as 10 is very low
                results.append({
                    "url": url,
                    "score": score,
                    "matched_sentence": sentence
                })

    return generate_report(results, total_sentences)


if __name__ == "__main__":
    text = input("Paste your text here:\n")
    report = run_plagiarism_check(text)

    print("\n=== PLAGIARISM REPORT ===")
    print(f"Total Plagiarism: {report['total_plagiarism_percent']}%")
    for r in report["sources"]:
        print(f"- {r['url']} → {r['score']}%")
