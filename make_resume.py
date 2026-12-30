from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
c=canvas.Canvas("Thanvi_Ravala_Resume.pdf",pagesize=letter)
c.setTitle("Thanvi Ravala — Resume")
w,h=letter
c.setFillColor(HexColor("#171c2a"));c.setFont("Helvetica-Bold",26);c.drawString(48,744,"THANVI RAVALA")
c.setFont("Helvetica",10);c.setFillColor(HexColor("#515b6c"));c.drawString(48,723,"Computer Science  |  Artificial Intelligence  |  Software Engineering")
c.setFont("Helvetica",9);c.drawString(48,706,"thanviravala3@gmail.com  •  linkedin.com/in/thanviravala  •  thanviravala3-ui.github.io")
c.linkURL("mailto:thanviravala3@gmail.com",(48,703,183,716),relative=0)
c.linkURL("https://www.linkedin.com/in/thanviravala",(191,703,332,716),relative=0)
c.linkURL("https://thanviravala3-ui.github.io",(343,703,512,716),relative=0)
y=674
def section(t):
 global y
 c.setFillColor(HexColor("#9b4c2a"));c.setFont("Helvetica-Bold",10);c.drawString(48,y,t.upper());c.setStrokeColor(HexColor("#e1dde0"));c.line(48,y-6,564,y-6);y-=27
def row(title,date,sub=None):
 global y
 c.setFillColor(HexColor("#171c2a"));c.setFont("Helvetica-Bold",11);c.drawString(48,y,title)
 c.setFont("Helvetica",10);c.setFillColor(HexColor("#515b6c"));c.drawRightString(564,y,date)
 y-=17
 if sub:c.drawString(48,y,sub);y-=17
 y-=7
section("Education")
row("Virginia Tech","Expected May 2027","B.S. Computer Science | Minor in Artificial Intelligence")
section("Experience")
row("IBM | Software Engineering Intern","May–Aug 2026")
row("Virginia Tech | Undergraduate Researcher","Dec 2025–Present")
row("Alferix | Software Engineer Intern","Jun–Aug 2025")
row("Waveyn | Software Engineer Intern","May–Aug 2024")
section("Projects")
for title,stack in [("Technical Documentation Assistant","Python, Bedrock, S3, FAISS, Streamlit"),("AWS Intelligent Log Analyzer","Python, Lambda, CloudWatch, Bedrock"),("Data Ingestion & Validation Service","Python, FastAPI, PostgreSQL, Docker"),("Cloud Retrieval & Job Queue System","Python, REST APIs"),("Fleet Semantic Platform","Node.js, Redis, React"),("IoT Control Cloud","AWS, Terraform, React"),("Semantic Search for Technical Notes","Python, FAISS")]:
 row(title,"",stack)
section("Certifications & leadership")
row("AWS Certified Solutions Architect – Associate","")
row("Alpha Omega Epsilon | Historian Officer","Apr 2026–Present")
c.save()
