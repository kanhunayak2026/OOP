from abc import ABC,abstractmethod
class Printer(ABC):
    @abstractmethod
    def print_doc(self,doc):
        pass
class Scanner(ABC):
    @abstractmethod
    def scan_doc(self,doc):
        pass
class Fax(ABC):
    @abstractmethod
    def fax_doc(self,doc):
        pass
class basicprinter(Printer):
    def print_doc(slef,doc):
        print(f"Printing : {doc}")
class AllOnePrinter(Printer,Scanner,Fax):
    def print_doc(self,doc):
        print(f"printing :{doc}")
    def scan_doc(Self,doc):
        print(f"scanning:{doc}")
    def fax_doc(self,doc):
        print(f"faxing{doc}")
basic = basicprinter()
basic.print_doc("Resume.pdf")  # Printing: Resume.pdf

office_pro = AllOnePrinter()
office_pro.print_doc("Report.pdf")
office_pro.scan_doc("ID_Card.png")       