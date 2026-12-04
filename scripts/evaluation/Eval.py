export CLASSPATH=/home/shivaniaithal/Testing_set_summaries/stanford-corenlp-3.7.0.jar

# Tokenize hypothesis and target files.
cat /home/shivaniaithal/Testing_set_summaries/Query.source | java edu.stanford.nlp.process.PTBTokenizer -ioFileList -preserveLines > test.hypo.tokenized
cat /home/shivaniaithal/Testing_set_summaries/Bart-test.txt | java edu.stanford.nlp.process.PTBTokenizer -ioFileList -preserveLines > test.hypo.target
files2rouge test.hypo.tokenized test.hypo.target