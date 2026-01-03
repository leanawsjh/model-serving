# Write a function evaluate_binary_classifier(y_true, y_pred_proba, threshold=0.5) that:
 
# Converts probabilities to binary predictions using the threshold.
# Computes TP, TN, FP, FN.
# Returns a dictionary with accuracy, precision, recall, F1, and the confusion matrix as [[TN, FP], [FN, TP]].
 
# Input
# y_true = [1, 0, 1, 1, 0, 0, 1, 0]
# y_pred_proba = [0.9, 0.2, 0.6, 0.4, 0.3, 0.8, 0.55, 0.1]
# threshold = 0.5



def eval_binary_classifer(y_true, y_pred_proba, threshold=0.5):

    # convert probability to predictions
    y_pred = [1 if p>=threshold else 0 for p in y_pred_proba ]
    
    # initalize 
    TP = TN = FP = FN = 0
    
    for yt, yp in zip(y_true, y_pred):
        if yt == 1 and yp ==1:
            TP += 1
        elif yt == 0 and yp ==0:
            TN += 1
        elif yt==1 and yp ==0:
            FN += 1
        else:
            FP += 1
        

    accuracy = (TP + TN)/(TP + TN + FP + FN)
    precision = TP/(TP+FP) if ((TP+FP) )> 0 else 0
    recall = TP/(TP+FN) if (TP+FN) > 0 else 0
    f1_score = (2* precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        "accuracy":accuracy, 
        "precision":precision, 
        "recall":recall,
        "f1_score":f1_score
        
        }

print(eval_binary_classifer(
    y_true = [1, 0, 1, 1, 0, 0, 1, 0], 
    y_pred_proba = [0.9, 0.2, 0.6, 0.4, 0.3, 0.8, 0.55, 0.1], 
    threshold=0.5
))
    
    






