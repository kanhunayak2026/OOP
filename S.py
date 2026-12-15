"""Your task:
Split this into 3 separate classes so each class has only one responsibility:

Student (data + calculate_average)

ReportCardPrinter (printing)

EmailNotifier (sending the email)"""
class Student:
    def __init__(self,name,grades):
        self.name=name
        self.grades=grades
    def calculate_avg(self):
        return sum(self.grades)/len(self.grades)
class ReportCardprinter:
    def print_report_card(self,student):
        avg=student.calculate_avg()
        print(f"student{student.name}| average:{avg:2f}")
class EmailNotifier:
    def send_email_to_parent(self,student,parent_email):
        avg=student.calculate_avg()
        print(f"sending email to {parent_email}:{student.name}'s average is{avg:.2f}")
s1=Student("Aarav",[85,90,78])
printer=ReportCardprinter()
printer.print_report_card(s1)
notifier=EmailNotifier()
notifier.send_email_to_parent(s1,"parent@example.com")
