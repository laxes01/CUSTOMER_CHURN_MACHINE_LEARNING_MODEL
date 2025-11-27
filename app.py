from flask import Flask,render_template,request
import pickle



# creating the object for class
app=Flask(__name__)




# loading the label encoder
with open('lb1.pkl','rb') as f:
    lb1=pickle.load(f)

with open('lb2.pkl','rb') as f:
    lb2=pickle.load(f)

with open('lb3.pkl','rb') as f:
    lb3=pickle.load(f)

with open('scaler.pkl', 'rb') as f:
    sc = pickle.load(f)

# loading the file
with open('customer_churn_model.pkl','rb') as f:
    model=pickle.load(f)         


def predict_churn(CreditScore=749,Geography='France',Gender='Male',Age=42,Tenure=1,Balance=129776.720000,NumOfProducts=2,HasCrCard=0,IsActiveMember=1,EstimatedSalary=143538.510000,Complain=0,Satisfaction_Score=5,Card_Type='GOLD',Point_Earned=942):
    lst = []

    lst=lst+[CreditScore]
    Geography=lb1.transform([Geography])
    lst=lst+list(Geography)
    Gender=lb2.transform([Gender])
    lst=lst+list(Gender)
    lst=lst+[Age,Tenure,Balance,NumOfProducts,HasCrCard,IsActiveMember,EstimatedSalary,Complain,Satisfaction_Score]
    Card_Type=lb3.transform([Card_Type])
    lst=lst+list(Card_Type)
    lst=lst+[Point_Earned]
    
    lst_scaled = sc.transform([lst])  
    pred = model.predict(lst_scaled)

    
    if pred==1:
        return "Customer is likely to churn"
    else:
        return "Customer is not likely to churn"


@app.route('/')
def index():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/predict', methods=['POST','GET'])
def predict():
    if request.method=='POST':
        CreditScore=int(request.form.get('CreditScore'))
        print(CreditScore)
        Geography=(request.form.get('Geography'))
        print(Geography)
        Gender=(request.form.get('Gender'))
        print(Gender)
        Age=int(request.form.get('Age'))
        print(Age)
        Tenure=int(request.form.get('Tenure'))
        print(Tenure)
        Balance=float(request.form.get('Balance'))
        print(Balance)
        NumOfProducts=int(request.form.get('NumOfProducts'))
        print(NumOfProducts)
        HasCrCard=int(request.form.get('HasCrCard'))
        print(HasCrCard)
        IsActiveMember=int(request.form.get('IsActiveMember'))
        print(IsActiveMember)
        EstimatedSalary=float(request.form.get('EstimatedSalary'))
        print(EstimatedSalary)
        Complain=int(request.form.get('Complain'))
        print(Complain)
        Satisfaction_Score=int(request.form.get('Satisfaction_Score'))
        print(Satisfaction_Score)
        Card_Type=(request.form.get('Card_Type'))
        print(Card_Type)
        Point_Earned=int(request.form.get('Point_Earned'))
        print(Point_Earned)
        result=predict_churn(CreditScore=CreditScore,Geography=Geography,Gender=Gender,Age=Age,Tenure=Tenure,Balance=Balance,NumOfProducts=NumOfProducts,HasCrCard=HasCrCard,IsActiveMember=IsActiveMember,EstimatedSalary=EstimatedSalary,Complain=Complain,Satisfaction_Score=Satisfaction_Score,Card_Type=Card_Type,Point_Earned=Point_Earned)
        print(result)

    return render_template("predict.html",prediction=result)

@app.route('/contact')
def contact():
    return render_template("contact.html")

@app.route('/result')
def result():
    return render_template("result.html")



if __name__=='__main__':
    app.run(debug=True)