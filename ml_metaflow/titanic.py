from metaflow import FlowSpec, step
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split


class MlFlow(FlowSpec):

    @step
    def start(self):
        self.data = load_wine()
        self.labels = self.data.data
        self.targets = self.data.target
        self.next(self.train)

    @step
    def train(self):
        X_train, X_test, y_train, y_test = train_test_split(
            self.labels, self.targets, test_size=0.2, random_state=42
        )
        clf = RandomForestClassifier()
        clf.fit(X_train, y_train)
        self.acc = accuracy_score(y_test, clf.predict(X_test))
        self.clafrr = classification_report(y_test, clf.predict(X_test))
        self.model = clf
        self.next(self.end)

    @step
    def end(self):
        print("accurancy:", self.acc)
        print("classification report:", self.clafrr)


if __name__ == "__main__":
    MlFlow()
