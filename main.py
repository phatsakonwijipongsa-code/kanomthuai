import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class KanomInstaller(Gtk.Window):
    def __init__(self):
        super().__init__(title="Kanomthuai OS Installer")
        self.set_default_size(800, 600)
        
        # จัด Layout หลัก
        self.stack = Gtk.Stack()
        self.stack.set_transition_type(Gtk.StackTransitionType.SLIDE_LEFT_RIGHT)
        
        # หน้าที่ 1: ตั้งค่าภาษา/ภูมิภาค
        self.region_page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.region_page.add(Gtk.Label(label="เลือกภูมิภาคและคีย์บอร์ด"))
        self.stack.add_titled(self.region_page, "region", "ภูมิภาค")
        
        # หน้าที่ 2: เลือกโปรแกรม
        self.software_page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.software_page.add(Gtk.CheckButton(label="ติดตั้ง LibreOffice"))
        self.software_page.add(Gtk.CheckButton(label="ติดตั้ง Firefox"))
        self.stack.add_titled(self.software_page, "software", "เลือกโปรแกรม")
        
        self.add(self.stack)

win = KanomInstaller()
win.connect("destroy", Gtk.main_quit)
win.show_all()
Gtk.main()
