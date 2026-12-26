import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import LeaveOneGroupOut

# Fake EEG-style features for 6 people (subjects) just to test your setup
rng = np.random.default_rng(42)
n_subjects = 6
samples_per_subject = 100
n_features = 8

X, y, groups = [], [], []
for s in range(n_subjects):
  shift = rng.normal(0, 0.8, size=n_features)  # each person's brain differs
  Xs = rng.normal(0, 1, size=(samples_per_subject, n_features)) + shift
  ys = (Xs[:, 0] + 0.5 * Xs[:, 1] > shift[0]).astype(int)
  X.append(Xs)
  y.append(ys)
  groups.append(np.full(samples_per_subject, s))

X = np.vstack(X)
y = np.concatenate(y)
groups = np.concatenate(groups)

# Leave-One-Subject-Out (LOSO) test
logo = LeaveOneGroupOut()
scores = []

for train_idx, test_idx in logo.split(X, y, groups):
  model = LogisticRegression()
  model.fit(X[train_idx], y[train_idx])
  preds = model.predict(X[test_idx])
  acc = accuracy_score(y[test_idx], preds)
  subject_id = groups[test_idx][0]
  scores.append(acc)
  print(f"Unseen Subject {subject_id}: accuracy = {acc:.3f}")

print(f"\nAverage cross-subject accuracy: {np.mean(scores):.3f}")
