from pathlib import Path
import pandas as pd
import joblib
from ucimlrepo import fetch_ucirepo
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, roc_curve
ROOT=Path(__file__).resolve().parent

def train():
    d=fetch_ucirepo(id=327)
    raw=pd.concat([d.data.features,d.data.targets],axis=1)
    df=raw.drop_duplicates().reset_index(drop=True)
    X=df.drop(columns='result'); y=df.result
    assert set(y)=={-1,1}
    a,b,c,e=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
    models={'Logistic Regression':make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,random_state=42)), 'Decision Tree':DecisionTreeClassifier(max_depth=10,random_state=42), 'Random Forest':RandomForestClassifier(n_estimators=100,random_state=42), 'SVM':make_pipeline(StandardScaler(),SVC(probability=True,random_state=42))}
    rows=[]; matrices={}; curves={}
    for name,m in models.items():
        m.fit(a,c); p=m.predict(b); q=m.predict_proba(b)[:,list(m.classes_).index(-1)]
        rows.append(dict(Model=name,Accuracy=accuracy_score(e,p),Precision=precision_score(e,p,pos_label=-1,zero_division=0),Recall=recall_score(e,p,pos_label=-1),F1=f1_score(e,p,pos_label=-1),AUC=roc_auc_score(e==-1,q)))
        matrices[name]=confusion_matrix(e,p,labels=[1,-1]); f,t,_=roc_curve(e,q,pos_label=-1); curves[name]=(f,t)
    importance=pd.Series(models['Random Forest'].feature_importances_,index=X.columns).sort_values(ascending=False)
    joblib.dump(dict(models=models,metrics=pd.DataFrame(rows),matrices=matrices,curves=curves,importance=importance,features=list(X.columns),df=df,raw_count=len(raw),samples=pd.concat([b,e],axis=1).groupby('result').head(1),train_count=len(a),test_count=len(b)),ROOT/'results.joblib')
    print(pd.DataFrame(rows).to_string(index=False))
if __name__=='__main__': train()
