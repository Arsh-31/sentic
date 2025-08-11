from django.shortcuts import render
from textblob import TextBlob

# Create your views here.

def analyze_sentiment(request):
    sentiment_result = None

    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            if polarity > 0:
                sentiment_result = "Positive"
            elif polarity < 0:
                sentiment_result = "Negative"
            else:
                sentiment_result = "Neutral"

    return render(request, "index.html", {"result": sentiment_result})
