
# Abdulsalam Accounting - برنامج عبدالسلام الردفاني
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
import json, os

accounts = ["1001 Cash","1002 Bank","1201 Customers","2001 Suppliers","3001 Capital","4001 Sales","5001 Purchases","5002 Rent","5003 Salaries"]

class Main(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation='vertical', padding=15, spacing=10, **kw)
        self.file = "data.json"
        self.data = json.load(open(self.file)) if os.path.exists(self.file) else []
        self.add_widget(Label(text="Abdulsalam Accounting\nby Abdulsalam Al-Radfani", font_size=22, size_hint_y=None, height=70))
        self.desc = TextInput(hint_text="Description / البيان", multiline=False)
        self.amount = TextInput(hint_text="Amount / المبلغ", input_filter='float', multiline=False)
        self.debit = Spinner(text=accounts[0], values=accounts)
        self.credit = Spinner(text=accounts[1], values=accounts)
        for w in [self.desc, self.amount, Label(text="Debit"), self.debit, Label(text="Credit"), self.credit]:
            self.add_widget(w)
        btn = Button(text="Add Entry / اضافة قيد", size_hint_y=None, height=55)
        btn.bind(on_press=self.add_entry)
        self.add_widget(btn)
        btn2 = Button(text="Trial Balance / ميزان المراجعة", size_hint_y=None, height=55)
        btn2.bind(on_press=self.trial)
        self.add_widget(btn2)
        self.out = Label(text="Ready", valign='top')
        sv = ScrollView(); sv.add_widget(self.out); self.add_widget(sv)

    def add_entry(self, *_):
        try:
            amt=float(self.amount.text)
        except:
            self.out.text="Enter valid amount"; return
        self.data.append({"desc":self.desc.text,"amount":amt,"debit":self.debit.text,"credit":self.credit.text})
        json.dump(self.data, open(self.file,'w'))
        self.out.text=f"Saved: {self.desc.text} - {amt}\nTotal entries: {len(self.data)}"

    def trial(self, *_):
        bal={}
        for e in self.data:
            bal[e['debit']]=bal.get(e['debit'],0)+e['amount']
            bal[e['credit']]=bal.get(e['credit'],0)-e['amount']
        txt="Trial Balance\n"
        td=tc=0
        for k,v in bal.items():
            if v>0: txt+=f"{k}: Debit {v}\n"; td+=v
            elif v<0: txt+=f"{k}: Credit {-v}\n"; tc+=-v
        txt+=f"\nTotal Debit={td} Credit={tc}\n{'BALANCED' if td==tc else 'NOT BALANCED'}"
        self.out.text=txt

class AbdulsalamAccountingApp(App):
    title = "Abdulsalam Accounting"
    def build(self):
        return Main()

if __name__ == "__main__":
    AbdulsalamAccountingApp().run()
