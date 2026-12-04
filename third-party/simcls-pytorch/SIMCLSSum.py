from src.model import SimCLS, GeneratorType

summarizer = SimCLS(generator_type=GeneratorType.Bart,
                    generator_path="facebook/bart-large-cnn",
                    scorer_path="andrejmiscic/simcls-scorer-cnndm")

with open("/home/abhishek/Objective-1/Multiple_Summary_Generation/Dataset_Prediction_SimCls/train.source", "r") as file:
    text = file.read()

f = open('SimCls-cnndm-Training-v3.txt', 'w')

# Split the file into multiple articles
articles = text.split("\n")
for i in range(67431, 287228):
    summ = summarizer(articles[i])
    fsum = str(summ).replace("[{'summary_text': '", "").replace("<n>", " ").replace("'}]", "").replace("[{'summary_text'", "").replace('"}]', "").replace("\\", "").replace(': "', "").replace("NEW", "").replace("\'s", "'s").replace(": ", "")
    print(fsum)
    f.write(fsum + "\n")




