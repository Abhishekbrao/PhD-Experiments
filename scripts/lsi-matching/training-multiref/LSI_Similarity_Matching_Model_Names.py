from gensim import corpora, models
import gensim
import nltk
from nltk.corpus import stopwords
nltk.download('stopwords')
nltk.download('punkt')
from nltk.tokenize import word_tokenize

# Preprocessing steps
def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token not in stop_words and len(token) > 2]
    return tokens

# Define the paths to your files
file_paths = [
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/BART.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/BRIO-Uncased.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/DISTILBART.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/Gold-Dataset.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/PEGASUS.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/PROPHETNET-Uncased.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/T5.txt',
    '/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/Query.txt'
]

# Open all files and read lines
file_contents = [open(file_path, 'r').readlines() for file_path in file_paths]

# Create an output file
#output_file_path = '/home/abhishek/Objective-1/Training set summaries/most_similar_document_training_set-3.txt'
#output_file = open(output_file_path, 'w')

f= open("/home/abhishek/Objective-1/Multiple Reference Summaries/CNNDM Training Set/Multiple-Reference Summaries/most_similar_document_training_names.txt", "w")
for i in range(0, 287228):
    # Extract the lines from each file
    documents = [lines[i].strip() for lines in file_contents[:-1]]  # Exclude the Query file
    if i < len(file_contents[-1]):
        query = file_contents[-1][i].strip()  # Extract the Query line
    else:
        query = ""
    
    # Preprocess the documents
    processed_docs = [preprocess(doc) for doc in documents]
    dictionary = gensim.corpora.Dictionary(processed_docs)
    corpus = [dictionary.doc2bow(doc) for doc in processed_docs]
    tfidf_model = gensim.models.TfidfModel(corpus)
    corpus_tfidf = tfidf_model[corpus]
    lsi_model = gensim.models.LsiModel(corpus_tfidf, id2word=dictionary, num_topics=2)

    # Preprocess the query
    processed_query = preprocess(query)
    query_bow = dictionary.doc2bow(processed_query)
    query_tfidf = tfidf_model[query_bow]
    query_lsi = lsi_model[query_tfidf]
    index = gensim.similarities.MatrixSimilarity(lsi_model[corpus_tfidf], num_features=2)
    similarity_scores = index[query_lsi]

    # Find the most similar document
    max_index = similarity_scores.argmax()
    most_similar_document = documents[max_index]

    if max_index==0:
        print("BART")
        f.write("BART"+"\n")
    elif max_index==1:
        print("BRIO")
        f.write("BRIO"+"\n")
    elif max_index==2:
        print("DISTILBART")
        f.write("DISTILBART"+"\n")
    elif max_index==3:
        print("Gold-Dataset")
        f.write("Gold-Dataset"+"\n")
    elif max_index==4:
        print("PEGASUS")
        f.write("PEGASUS"+"\n")
    elif max_index==5:
        print("PROPHETNET")
        f.write("PROPHETNET"+"\n")
    elif max_index==6:
        print("T5")
        f.write("T5"+"\n")
   # f.write(most_similar_document+"\n")