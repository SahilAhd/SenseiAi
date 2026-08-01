
# Report Generator

def generate_report(scores):

    overall = round(
        (
            scores["communication"]
            + scores["confidence"]
            + scores["technical"]
            + scores["leadership"]
        ) / 4,
        2
    )

    report = f"""
# 📄 Interview Report

## ⭐ Overall Score

**{overall}/10**

---

## 📊 Scores

- **Communication:** {scores["communication"]}/10

- **Confidence:** {scores["confidence"]}/10

- **Technical Knowledge:** {scores["technical"]}/10

- **Leadership:** {scores["leadership"]}/10

---

## 💬 AI Feedback

{scores["feedback"]}

---

## 🎯 Hiring Recommendation
"""

    if overall >= 8.5:
        report += """
✅ Strongly Recommended

Excellent communication and interview performance.
"""

    elif overall >= 7:
        report += """
✅ Recommended

Good overall performance with minor improvements needed.
"""

    elif overall >= 5:
        report += """
⚠️ Consider After Improvement

Candidate shows potential but should improve communication and confidence.
"""

    else:
        report += """
❌ Not Recommended

Needs significant improvement before interviews.
"""

    return report