# Code Preparation – Sentiment Analysis of the 2026 Philippine Fuel Crisis

One folder per task of the notebook `Sentiment_Analysis_Fuel_Crisis.ipynb`. Inside each folder there is one file per function or code step. Each file has **what it does**, the **exact code** (copied from the notebook), a **line-by-line explanation**, and **possible teacher questions**.

> **Where is the model?** The ML training is in `Task4_ML_Sentiment/02`–`04`. The lexicon scoring is in `Task3_Lexicon_Sentiment/02`.

## [Task 1 – Data Collection](Task1_Data_Collection/README.md)

- [Step 1 – Install and import libraries](Task1_Data_Collection/01_Install_and_Import.md)
- [Step 2 – Load the YouTube API key](Task1_Data_Collection/02_Load_API_Key.md)
- [Step 3 – `extract_video_id()` and the settings](Task1_Data_Collection/03_extract_video_id.md)
- [Step 4 – Check each video's comment count](Task1_Data_Collection/04_Video_Overview.md)
- [Step 5 – `comment_row()`](Task1_Data_Collection/05_comment_row.md)
- [Step 5 – `fetch_replies()`](Task1_Data_Collection/06_fetch_replies.md)
- [Step 5 – `fetch_comments()`](Task1_Data_Collection/07_fetch_comments.md)
- [Step 5 – Download loop and save `raw_comments.csv`](Task1_Data_Collection/08_Download_Loop_and_Save.md)
- [Step 6 – Remove empty and spam comments](Task1_Data_Collection/09_Remove_Empty_and_Spam.md)

## [Task 2 – Preprocessing](Task2_Preprocessing/README.md)

- [Step 7 – `detect()` (language detection)](Task2_Preprocessing/01_detect.md)
- [Step 8 – Load the NLLB-200 translation model](Task2_Preprocessing/02_Load_NLLB_Model.md)
- [Step 8 – `split_pieces()`](Task2_Preprocessing/03_split_pieces.md)
- [Step 8 – `translate_pieces()`](Task2_Preprocessing/04_translate_pieces.md)
- [Step 8 – Translate all non-English comments](Task2_Preprocessing/05_Translation_Loop.md)
- [Step 9 – Save `translated_comments.csv`](Task2_Preprocessing/06_Save_Translated.md)
- [Step 10 – Check translation quality](Task2_Preprocessing/07_Check_Translation_Quality.md)
- [Step 11 – Set up the NLP libraries](Task2_Preprocessing/08_NLP_Setup.md)
- [Step 12 – `light_clean()`](Task2_Preprocessing/09_light_clean.md)
- [Step 12 – `full_clean()`](Task2_Preprocessing/10_full_clean.md)
- [Step 12 – `lemmatize()`](Task2_Preprocessing/11_lemmatize.md)
- [Step 12 – The full preprocessing pipeline](Task2_Preprocessing/12_Preprocessing_Pipeline.md)

## [Task 3 – Lexicon-Based Sentiment](Task3_Lexicon_Sentiment/README.md)

- [Step 13 – `to_label()`](Task3_Lexicon_Sentiment/01_to_label.md)
- [Step 13 – Scoring with VADER, TextBlob and AFINN](Task3_Lexicon_Sentiment/02_Lexicon_Scoring.md)
- [Step 13 – `majority()`](Task3_Lexicon_Sentiment/03_majority.md)
- [Step 14 – Summary charts and agreement](Task3_Lexicon_Sentiment/04_Summary_Charts.md)

## [Task 4 – ML-Based Sentiment Analysis](Task4_ML_Sentiment/README.md)

- [Step 15 – Load the manually labelled comments](Task4_ML_Sentiment/01_Load_Ground_Truth.md)
- [Step 16 – Train/test split, TF-IDF and the two models](Task4_ML_Sentiment/02_Split_and_Model_Setup.md)
- [Step 16 – `scores()`](Task4_ML_Sentiment/03_scores.md)
- [Step 16 – Grid search, training and cross-validation](Task4_ML_Sentiment/04_Training_Loop.md)
- [Step 17 – Compare all methods and save results](Task4_ML_Sentiment/05_Evaluation_Tables.md)
- [Step 17 – Confusion matrices for every method](Task4_ML_Sentiment/06_All_Confusion_Matrices.md)
- [Step 17 – What did Logistic Regression learn?](Task4_ML_Sentiment/07_Top_Words.md)

## [Task 5 – Comparative Analysis](Task5_Comparative_Analysis/README.md)

- [Step 18 – Predict every comment and compare distributions](Task5_Comparative_Analysis/01_Final_Predictions_and_Distribution.md)
- [Step 18 – Where VADER and humans disagree](Task5_Comparative_Analysis/02_VADER_Errors.md)
- [Step 19 – Discussion: answers to say out loud](Task5_Comparative_Analysis/03_Discussion_Summary.md)
