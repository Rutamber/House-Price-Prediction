# House pricing prediction using Random Forest 🌲🏠🌲.
This project is based on the kaggle course ***Introduction to Machine Learning*** and the project used to teach the course. This is the final version I submitted to complete the course. 

# Overview and Motivation 📈📙:
I recently completed *Imperial College London's* [***Mathematics for Machine Learning: Linear Algebra***](https://coursera.org/verify/8EMZ9IN0S05M) course on **Coursera** and earned a 96% Grade overall. 

After I completed it, I wanted to learn the *coding* side of Machine Learning as well and Hence, I joined Kaggle's ***Intro to ML*** Microcourse to learn exactly that.

This project is the final code I wrote to mark the course as complete and I am sharing it on GitHub as a proof of my growing CS Skills.

# What does the code do? 🤔🤖:
## In brief: 
The code uses the existing dataset of multiple entries comprising of various variables that affect House prices and calculates the *predicted* price of the House along with its *MAE* in USD.

## In Detail: 
The code consists of a file *data.csv* which has 50 entries of different houses and details about their qualities such as: 
1. Lot Area
2. Year Built
3. First Floor Area in square feet
4. Second Floor Area in square feet
5. No. of bedrooms and bathrooms
6. Sale price
> These entries in the *data.csv* file were generated using an LLM.

The main python code *main.py* reads the data and predicts the current price of the house using **Random Forest**.

The index of the house and its predicted price is then stored in another file titled *submission.csv*.

The code also calculates and displays the **MAE** (Mean Absolute Error) that is, in simpler terms how *off* the data is in terms of USD. More the data provided, smaller is the MAE.
The current MAE of the given data is **$13,612** that is the price of the houses may be off by $13.6k approx.

<img width="587" height="33" alt="image" src="https://github.com/user-attachments/assets/543e724e-154b-4e59-b53b-d2489f327ea1" />


# Tech Stack 🔧:
- Python 
- pandas
- scikit-learn

# Limitations 🔴🚫:
Since it is a beginner project, It has certain limitations:
1. User cannot enter the data themselves. It is already hardcoded in the *data.csv* file. However the developer can edit it themselves by altering the *data.csv* file.
2. The MAE score here is more than the models that are used in real life. Models useful in real world have MAE scores less than a thousand. 

# Credits and Credentials 💳📧:
This code is directly based on the ***Iowa House pricing dataset*** that is a part of [Kaggle's Intro to ML course](https://www.kaggle.com/learn/intro-to-machine-learning) and hence a large portion of the code mimics the final project made by me at the end of the course.

# Feedback 📜🪶:
Any Feedback on the code, dataset or further improvements is always appreciated.

---
## Connect with me: 
[My Linkedin](https://www.linkedin.com/in/rutamber) |
[My Kaggle Profile](https://www.kaggle.com/rutamber)
