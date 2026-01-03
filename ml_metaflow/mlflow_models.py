from metaflow import FlowSpec, Parameter, step
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, f1_score, recall_score, precision_score

import mlflow

class Mlmetaflow(FlowSpec):
    """These are the parameters"""
    n_splits = Parameter("n_splits", default=5)
    n_estimators = Parameter("n_estimators", default=100)
    random_state = Parameter("random_state", default=42)

    @step
    def start(self):
        """This is starting step and will load the data"""
        data = load_breast_cancer()
        X = data.data
        y = data.target
        self.X = X
        self.y = y
        self.next(self.train)
    
    @step
    def train(self):
        """THis is the training step"""
        mlflow.set_experiment("Breat_c")
        X_train, X_test, y_train, y_test = train_test_split(
            self.X, self.y, test_size=0.2, random_state=42)

        with mlflow.start_run():
            # load model and fit
            clf = RandomForestClassifier(
                # n_splits=self.n_splits, 
                n_estimators=self.n_estimators, 
                random_state=self.random_state
                                         )
            clf.fit(X_train, y_train)

            # log model in model registry
            model_info = mlflow.sklearn.log_model(sk_model = clf, artifact_path= "breat_c",
                                                  registered_model_name="BreastCancerClassifier")


            y_pred = clf.predict(X_test)
            self.acc = accuracy_score(y_test, y_pred)
            self.recall = recall_score(y_test, y_pred)
            self.precision = precision_score(y_test, y_pred)
            self.f1 = f1_score(y_test, y_pred)
            self.model = clf
            mlflow.log_metrics({
                "accuracy": self.acc,
                "recall": self.recall,
                "precision": self.precision,
                "f1_score": self.f1
            })
        self.next(self.end)

    @step
    def end(self):
        """This is the end step"""
        print("This is the end")
        print(f"Accuracy: {self.acc:.4f}")
        print(f"Recall: {self.recall:.4f}")
        print(f"Precision: {self.precision:.4f}")
        print(f"F1 Score: {self.f1:.4f}")

if __name__=="__main__":
    Mlmetaflow()

