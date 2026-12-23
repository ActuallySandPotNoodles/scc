from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QProgressBar, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStackedWidget, QTextBrowser,
    QWidget, QMessageBox)


class dev_env():
    def main(self):
        ui.enter.clicked.connect(lambda: ui.stackedWidget.setCurrentIndex(1))       
        ui.software.clicked.connect(lambda: ui.stackedWidget_2.setCurrentIndex(1))
        ui.music.clicked.connect(lambda: ui.stackedWidget_2.setCurrentIndex(2))
        ui.renders.clicked.connect(lambda: ui.stackedWidget_2.setCurrentIndex(3))
        ui.life.clicked.connect(lambda: ui.stackedWidget_2.setCurrentIndex(4))
        ui.lateron.clicked.connect(lambda: ui.stackedWidget_2.setCurrentIndex(5))
        ui.offload.clicked.connect(lambda: self.unload(self))

        ui.label_21.setGraphicsEffect(sandstuff.mintglow())
        ui.label_5.setGraphicsEffect(sandstuff.mintglow())
        ui.label_8.setGraphicsEffect(sandstuff.mintglow())
        ui.label_40.setGraphicsEffect(sandstuff.mintglow())
        ui.label_52.setGraphicsEffect(sandstuff.mintglow())
        ui.label_53.setGraphicsEffect(sandstuff.mintglow(mtip=0.5))
        ui.label_48.setGraphicsEffect(sandstuff.mintglow(mtip=0.5))
        ui.label_54.setGraphicsEffect(sandstuff.mintglow())

        ui.label.setGraphicsEffect(sandstuff.mintglow())
        ui.label_2.setGraphicsEffect(sandstuff.mintglow(r=51, g=122, b=255))
        ui.label_3.setGraphicsEffect(sandstuff.mintglow(224, 27, 36))
        ui.label_4.setGraphicsEffect(sandstuff.mintglow(153, 193, 241))
    def unload(self):
        reply = QMessageBox.warning(
        Form,
        "Warning",
        "This will make it where you have to re-download the files for this app on next launch",
        QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel,
        QMessageBox.StandardButton.Cancel,
        )
        if reply == QMessageBox.StandardButton.Ok:
            Form.close()
            sandstuff.system(f'rm -fr {crdir}')

import os
crdir = os.path.expanduser("~/.cache/scc2026")



if __name__ == "__main__":
    import uxi as uix
    import sys, sandstuff
    app = QApplication(sys.argv)
    if not os.path.exists(crdir):
        cmd = """{
  mkdir -p ~/.cache/scc2026 &&
  echo "0"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Blokes.png" &&
  echo "4"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/diginum.png" &&
  echo "9"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/mintedit.png" &&
  echo "13"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_25_0.png" &&
  echo "17"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_25.png" &&
  echo "22"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/ic_renders.png" &&
  echo "26"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_48.png" &&
  echo "30"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/SandName(1).png" &&
  echo "35"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_58.png" &&
  echo "39"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_27_12.png" &&
  echo "43"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Screenshot_20260928_213028.png" &&
  echo "48"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_25_32.png" &&
  echo "52"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Frame 103.png" &&
  echo "57"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandle (christmas).png" &&
  echo "61"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/ic_speaker.png" &&
  echo "65"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/ic_heart.png" &&
  echo "70"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/IMG_27_09_2026_16_26_24.png" &&
  echo "74"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Screenshot_20260928_212937.png" &&
  echo "78"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/apps_tr.png" &&
  echo "83"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandkey.png" &&
  echo "87"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandchroma.png" &&
  echo "91"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sanddice.png" &&
  echo "96"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/Lemonde.jpg" &&
  echo "96"; wget -q -P ~/.cache/scc2026 "https://raw.githubusercontent.com/ActuallySandPotNoodles/scc/refs/heads/main/2026/res/sandTestMix.jpg" &&
  echo "100";
} | zenity --progress --title="Downloading scc2026" --auto-close"""
        sandstuff.system(cmd)
        
    Form = QWidget()
    ui = uix.Ui_Form()
    ui.setupUi(Form)
    Form.show()
    dev_env.main(dev_env)
    sys.exit(app.exec())
