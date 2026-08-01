from fpdf import FPDF
import os

class BusinessReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Global Superstore Business Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, text):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 8, text)
        self.ln()

def generate_report():
    pdf = BusinessReport()
    pdf.add_page()

    # Introduction
    pdf.chapter_title('Executive Summary')
    pdf.chapter_body(
        "This report summarizes the findings from the Exploratory Data Analysis (EDA) "
        "and Business Intelligence phases of the Global Superstore data project. "
        "Our objective was to identify high-profit regions, evaluate discount strategies, "
        "and isolate core drivers of business performance."
    )

    # Findings
    pdf.chapter_title('Key Findings')
    findings = (
        "1. Sales Distribution: Sales are highly skewed. The majority of transactions are small, "
        "while a small fraction of large transactions drive significant revenue.\n\n"
        "2. Discount vs Profit: There is a strong negative correlation between the discount offered "
        "and the resulting profit. Deep discounts frequently result in net losses and should be restricted.\n\n"
        "3. Regional Performance: Certain regions significantly outperform others in terms of both "
        "total sales and profit margins, indicating where marketing and inventory should be focused.\n\n"
        "4. Forecasting: Baseline machine learning models (Random Forest) demonstrate that profit can be "
        "reasonably estimated based on Sales and Discount levels, allowing for more proactive financial planning."
    )
    pdf.chapter_body(findings)

    # Recommendations
    pdf.chapter_title('Recommendations')
    recommendations = (
        "1. Restructure Discount Policies: Limit discounts in underperforming categories to protect margins.\n"
        "2. Focus on Top Customers: Develop loyalty and retention programs for the top 5 customers who "
        "generate outsized revenue.\n"
        "3. Regional Strategy: Reallocate underperforming marketing budget toward the most profitable regions.\n"
        "4. Data-Driven Dashboarding: Utilize the newly developed Streamlit dashboard to continuously "
        "monitor these KPIs in real-time."
    )
    pdf.chapter_body(recommendations)
    
    # Optional image inclusion if files exist
    img_path = os.path.join('reports', 'figures', 'discount_vs_profit.png')
    if os.path.exists(img_path):
        pdf.add_page()
        pdf.chapter_title('Chart: Discount vs Profit')
        pdf.image(img_path, x=20, w=170)

    # Save
    reports_dir = 'reports'
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
    output_path = os.path.join(reports_dir, 'report.pdf')
    pdf.output(output_path)
    print(f"Report successfully generated at {output_path}")

if __name__ == "__main__":
    generate_report()
