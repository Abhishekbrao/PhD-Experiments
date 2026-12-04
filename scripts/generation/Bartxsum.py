from transformers import pipeline
summarizer = pipeline("summarization", model="facebook/bart-large-xsum") 
with open("/home/abhishek/CNNDM/train.source", "r") as file:
    text = file.read()
f=open('bartlargexsum.txt','w')
# Split the file into multiple articles
articles = text.split("\n")
for i in range(0,287227):
    #print(summarizer(articles[i], truncation=True, max_length=512, min_length=30, do_sample=False))
    summ=summarizer(articles[i], max_length=130, min_length=30, do_sample=False,truncation=True)
    fsum=str(summ).replace("[{'summary_text': '","").replace("<n>"," ").replace("'}]","").replace("[{'summary_text'","").replace('"}]',"").replace("\\","").replace(': "',"").replace("NEW","").replace("\'s","'s").replace(": ","")
    print(fsum)
    f.write(fsum + "\n")

