
import sys
#import typing
#from PyQt5 import QtCore
from PyQt5.uic import loadUi
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton,QMainWindow,QLineEdit, QVBoxLayout, QLabel, QTextEdit,QDialog,QPlainTextEdit,QListWidgetItem,QMessageBox,QFileDialog
from PyQt5.QtCore import QFile
#from PyQt5.QtGui import QIcon
class GUI(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("Project2.ui",self)
        self.setWindowTitle("My App")
        self.setGeometry(100,100,400,200)
        
        #self.Button3.clicked.connect(self.gotoscreen2)
        #self.Button.clicked.connect(self.show_course)
        #self.Button_2.clicked.connect(self.show_course2)
        self.Button_3.clicked.connect(self.grade_gpa)
        self.Button_4.clicked.connect(self.cgpa_calculation)
        self.State.clicked.connect(self.course_gpa)
        self.remark1.clicked.connect(self.classdegree)
        self.Reset.clicked.connect(self.reset)
        
        self.course = []
        self.credit_unit = [ ]
        self.Gpa =[ ]
        self.CGPA = None
        self.dict1 = None 
        self.statement1 = None
        self.Carry = [ ]
        self.data = None
        # self.course.append(self.Course.toPlainText())
        # button1 = QPushButton("Enter")
        
       
        
        
    
        
       
       
    # def show_course2(self):
         #self.credit_unit.append(int(self.Credit_unit2.toPlainText()))
         #print(self.credit_unit)
        
    def grade_gpa(self):
       
        
        #for item1 in  self.Course.toPlainText():
        
        if " " in self.course:
            self.course.remove(" ")
        elif not self.Course.toPlainText():
            QMessageBox.warning(self,"Error","please enter a course")
        elif len(self.Course.toPlainText()) != 7:
           QMessageBox.warning(self,"Error","Course must contain seven character")
        elif  self.Course.toPlainText().isalnum() != True:
            QMessageBox.warning(self,"Error","course should be alphanumeric value")
        elif self.Course.toPlainText() in self.course:
            QMessageBox.information(self,"NOTE","This courses already exit")
        else:       
                self.course.append(self.Course.toPlainText().upper())
        
        
        for item in self.course:
            if item in self.course == self.Course.toPlainText():
                self.course.reverse()
                self.course.remove(self.Course.toPlainText())
                QMessageBox.information(self,"Note","This courses already exit")
                for item1 in self.course:
                    self.credit_unit.remove(item1)
                    
                    if self.Gpa != [ ]:
                        self.Gpa.pop()
                        
               
            else:
                self.Message.setText(" ")
            
            
            #credit unit functions
        if len(self.course) != 0:
            for item in self.Credit_unit2.toPlainText().strip():                       
                
                self.credit_unit.append(int(item))
            print(self.credit_unit)
          
            print(self.course)
            #print(self.course)

     
            if self.grade.toPlainText().capitalize()== "A":
                self.Gpa.append(5 * (int(self.Credit_unit2.toPlainText())))
            elif self.grade.toPlainText().capitalize() == "B":
                self.Gpa.append(4 * (int(self.Credit_unit2.toPlainText())))
            elif self.grade.toPlainText().capitalize() == "C":
                self.Gpa.append(3 * (int(self.Credit_unit2.toPlainText())))
            elif self.grade.toPlainText().capitalize() == "D":
                self.Gpa.append(2 * (int(self.Credit_unit2.toPlainText())))
            elif self.grade.toPlainText().capitalize() == "E":
                self.Gpa.append(1 * (int(self.Credit_unit2.toPlainText())))
            elif self.grade.toPlainText().capitalize() == "F":
                self.Gpa.append(0 * (int(self.Credit_unit2.toPlainText())))
                self.Carry.append(self.Course.toPlainText())
            else:
                print("Error---------grade must be one of the following [A, B, C, D, E or F]")
                print(self.Gpa)
                
        else:
            self.credit_unit.clear()
            self.Gpa.clear()       
    
      
        
                
            
            

    def cgpa_calculation(self):
        if len(self.Gpa) !=0 and len(self.credit_unit) !=0:
            import math
            self.CGPA =(sum(self.Gpa) / sum(self.credit_unit))
        #b = "\n".join(self.CGPA)
        #str(self.CGPA)
        #print(self.CGPA)
            rtt = round(self.CGPA,2)
            self.Result.setText(str(rtt))
        else:
             QMessageBox.warning(self,"Error","You have no information to calculate")
            
    def classdegree(self):
        
        if  self.CGPA >= 4.50:
            self.Result_2.setText("First class")
        elif self.CGPA >= 3.50 :
            self.Result_2.setText("Second class upper")
        elif self.CGPA >= 2.50 :
            self.Result_2.setText("Second class lower")
        elif self.CGPA >= 1.50 :
            self.Result_2.setText("Third class")
        else:
            self.Result_2.setText("Pass Degree")
            
    
    
    def course_gpa(self):
        
        dict1 = dict(zip((self.course),(self.Gpa)))
        seperator ="     "
        for key,Value in dict1.items():
            self.statement1 = (f"{key}{seperator}{Value}")
            item = QListWidgetItem(self.statement1)
            self.Statement.addItem(item)
            #self.Statement.setPlainText(self.statement1)
            print(self.statement1)
            
             
        if  0 in self.credit_unit :
            self.Carry.append(self.Course.toPlainText().upper())
                
        for item_text in self.Carry:
                 
            item1 = QListWidgetItem(item_text)
            self.Statement_2.addItem(item1)
        print(self.Carry)
                
                
                
        
        print(self.Carry)
                #self.Statement.setPlainText(self.statement1)
            #print(self.statement1)
    
    def reset(self):
        self.course.clear()
        self.credit_unit.clear()
        self.Gpa.clear()  
        item2 = QListWidgetItem(" ")
        self.Statement.addItem(item2)      
        
        
        
        
    
    

    
        
        
        

        
        
        
        
        #button1 = QPushButton("play")
        #button1.clicked.connect(self.use_button)
        
        #self.setCentralWidget(button1)
        #layout = QVBoxLayout()
        
        #self.Enter_course_label = QLabel("Enter a course:")
        #layout.addWidget(self.Enter_course_label)
        
        #self.Enter_course = QLineEdit()
        #layout.addWidget(self.Enter_course)
        
    #def use_button(self):
        #print("I just clicked play")
        
        


if __name__ == "__main__":
    
    app = QApplication(sys.argv)
    gui = GUI()
    gui.show()
    widget = QtWidgets.QStackedWidget()
    widget.setFixedHeight(300)
    widget.setFixedWidth(400)
    #window.show()
    sys.exit(app.exec_())