# Bank Marketing Dataset Analysis

This project analyzes the **Bank Marketing Dataset** (Portuguese banking institution) using **Pandas** for data manipulation and **Matplotlib/Seaborn** for visualization.

It was created as part of an assignment to:
- Load and explore a dataset.
- Perform basic analysis.
- Create clear visualizations.
- Summarize findings.

---

## 📂 Files in This Repository

| File / Folder                | Description |
|------------------------------|-------------|
| `bank_marketing_analysis.py` | Main Python script performing data loading, analysis, and plotting. |
| `findings.txt`               | Automatically generated summary of insights from the analysis. |
| `plots/`                     | Folder containing saved plots (PNG format). |
| `bank-full.csv` *(optional)* | Dataset used for the analysis (if small enough to include). If not, see Dataset section below. |

---

## 📝 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/TimothyHogi/Bank_Marketing_Analysis.git
   cd Bank_Marketing_Analysis
Install required Python libraries:

bash
Copy code
pip install pandas matplotlib seaborn
Run the script:

bash
Copy code
python bank_marketing_analysis.py
All plots will be saved in the plots folder, and the findings summary will be saved in findings.txt.

📊 Visualizations Produced
Line Chart – Total call duration by month.

Bar Chart – Average call duration per job category.

Histogram – Age distribution of clients.

Scatter Plot – Relationship between client age and call duration.

📈 Key Insights (from findings.txt)
Average call duration varies significantly by job; retirees and students have longer calls on average.

The month with the highest total call duration is usually May, indicating more intense campaigns.

Most clients are between 30 and 40 years old.

Some job groups respond better to marketing (higher subscription rates).

📚 Dataset
This analysis uses the Bank Marketing Dataset from the UCI Machine Learning Repository:
https://archive.ics.uci.edu/dataset/222/bank+marketing

If the dataset is not included in this repo, please download bank-full.csv from the above link and place it in the project folder before running the script.

🛠️ Technologies Used
Python 3.x

Pandas

Matplotlib

Seaborn

✨ Ubuntu Principles
“A person is a person through other persons.” – Ubuntu Philosophy

This project embodies community and respect by using shared data resources, handling errors gracefully, and organizing results for others to view and reuse.

📬 Author
Timothy Hogi
