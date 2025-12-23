def generate_report(results, total_sentences):
    # Count unique sentences that were found to be plagiarized
    plagiarized_sentences = set(r["matched_sentence"] for r in results)
    count = len(plagiarized_sentences)
    
    if total_sentences > 0:
        percent = (count / total_sentences) * 100
    else:
        percent = 0

    report = {
        "total_plagiarism_percent": round(percent, 2),
        "sources": results
    }
    return report
