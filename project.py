from transformers import pipeline

positive_count = 0
negative_count = 0

sentiment_analyzer = pipeline("sentiment-analysis")

while True:
    user_input = input("Enter a comment (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break

    
    result = sentiment_analyzer(user_input)
    label = result[0]['label']
    score = result[0]['score']
    print(user_input, "=>", label, score)

    if label == "POSITIVE":
        positive_count += 1
    elif label == "NEGATIVE":
        negative_count += 1

print("Total Positive Comments:", positive_count)
print("Total Negative Comments:", negative_count)
