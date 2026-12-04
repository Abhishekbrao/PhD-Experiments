from transformers import pipeline
summarizer = pipeline("summarization", model="Yale-LILY/brio-cnndm-uncased",use_fast=False,device=0) 
with open("/home/abhishek/Objective-1/Multiple_Summary_Generation/Dataset_Prediction/train.source", "r") as file:
    text = file.read()
f=open('brio-cnndm-uncasedTraining.txt','w')
# Split the file into multiple articles
articles = text.split("\n")
for i in range(0,287228):
    #print(summarizer(articles[i], truncation=True, max_length=512, min_length=30, do_sample=False))
    summ=summarizer(articles[i], max_length=130, min_length=30, do_sample=False,truncation=True)
    fsum=str(summ).replace("[{'summary_text': '","").replace("<n>"," ").replace("'}]","").replace("[{'summary_text'","").replace('"}]',"").replace("\\","").replace(': "',"").replace("NEW","").replace("\'s","'s").replace(": ","")
    print(fsum)
    f.write(fsum + "\n")