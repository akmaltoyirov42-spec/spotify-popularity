# spotify song popularity

![Python](https://img.shields.io/badge/python-3.11-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5-orange)

spotify gives every song a set of audio features — danceability, energy, valence (how happy it sounds), tempo, loudness, acousticness. tried to predict if a song will be popular using only these numbers.

dataset: ~30k songs across 6 genres with popularity scores from 0 to 100.

---

## results

| model | ROC-AUC | accuracy |
|---|---|---|
| Logistic Regression | 0.71 | 0.67 |
| **Gradient Boosting** | **0.77** | **0.72** |
| Random Forest | 0.76 | 0.71 |

it's not an easy prediction — audio features alone only explain part of popularity. artist name, release timing, playlist placement all matter too but we don't have that data here.

---

## what the notebook covers

- popularity distribution across the dataset
- avg popularity by genre
- how audio features differ across genres (rap has high speechiness, edm has low acousticness — obvious in hindsight)
- popular vs not-popular comparison histograms for each feature
- logistic regression, random forest, gradient boosting — compare all three
- feature importance from random forest
- correlation of each audio feature with popularity score

---

## interesting finds

- loudness has the strongest positive correlation with popularity
- acousticness is negatively correlated — acoustic songs trend less popular in this dataset (makes sense, most popular stuff is produced)
- valence (happiness) barely correlates with popularity — sad songs do just fine
- genre matters a lot, encoding it gives a real accuracy boost

---

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/spotify-popularity.git
cd spotify-popularity
pip install -r requirements.txt

python data/download.py
jupyter notebook notebook.ipynb
```

---

## what's next

want to add the artist's follower count and release year as features — those probably explain a lot of the variance that audio features can't. also thinking about a recommender: given songs you like, find similar ones by audio feature distance.

---

pandas, numpy, scikit-learn, matplotlib, seaborn, jupyter
