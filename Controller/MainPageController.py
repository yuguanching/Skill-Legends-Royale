import pandas as pd
from SkillLegendsRoyaleUI import Ui_MainWindow
from PyQt5.QtWidgets import *
from Dto.hero import HeroProfile
from PyQt5.QtCore import Qt
from PyQt5 import QtGui


class MainPageController(QMainWindow):
    hero_input_data : list[HeroProfile] = list()
    skill_set : list[QCheckBox] = list()
    local_file_path = "./選技角色分析表.xlsx"
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.group_up_skill()
        self.__setup_control()
        self.read_hero_input_data()

    
    def read_hero_input_data(self):
        temp_df = pd.read_excel(                
            self.local_file_path,
            sheet_name="工作表1",
            usecols="B:N",
            names=["名稱", "普攻流", "閃避流", "暴擊流", 
                   "生命流", "回復流", "大招流", "中毒流", 
                   "冰凍流", "護盾流", "易傷流", "精靈流", 
                   "怒氣流"],
        )
        record_list = temp_df.to_dict("records")
        for value in record_list:
            skill_data_set = {
                "普攻流":value["普攻流"], 
                "閃避流":value["閃避流"], 
                "暴擊流":value["暴擊流"], 
                "生命流":value["生命流"], 
                "回復流":value["回復流"], 
                "大招流":value["大招流"], 
                "中毒流":value["中毒流"], 
                "冰凍流":value["冰凍流"], 
                "護盾流":value["護盾流"], 
                "易傷流":value["易傷流"], 
                "精靈流":value["精靈流"], 
                "怒氣流":value["怒氣流"]
            }
            self.hero_input_data.append(HeroProfile(value["名稱"], skill_data_set))

    def group_up_skill(self):
        self.skill_set.append(self.ui.normal_attack_checkbox)
        self.skill_set.append(self.ui.dodge_checkbox)
        self.skill_set.append(self.ui.critical_hit_checkbox)
        self.skill_set.append(self.ui.life_checkbox)
        self.skill_set.append(self.ui.recover_checkbox)
        self.skill_set.append(self.ui.ultimate_checkbox)
        self.skill_set.append(self.ui.poison_checkbox)
        self.skill_set.append(self.ui.frozen_checkbox)
        self.skill_set.append(self.ui.shield_checkbox)
        self.skill_set.append(self.ui.fragile_checkbox)
        self.skill_set.append(self.ui.elf_checkbox)
        self.skill_set.append(self.ui.fury_checkbox)

    def __setup_control(self):

        self.setWindowIcon(QtGui.QIcon('cute-cat.png'))
        self.ui.reset_button.clicked.connect(self.__reset_page)
        self.ui.submit_button.clicked.connect(self.__calculate_proper_hero_set)

    
    def __reset_page(self):
        for value in self.skill_set:
            value.setCheckState(0)
        self.ui.print_result_window.setText("")
        return
    
    def __calculate_proper_hero_set(self):
        banned_skill_list = list()
        for value in self.skill_set:
            if value.checkState() == Qt.CheckState.Checked:
                banned_skill_list.append(value.text())

        if len(banned_skill_list) < 4:
            QMessageBox.warning(self, "警告", "禁用流派選擇少於4個")
            return 
        elif len(banned_skill_list) > 4:
            QMessageBox.warning(self, "警告", "禁用流派選擇多於4個")
            return 
        else:
            proper_hero_list :list[HeroProfile] = list()
            # 根據禁用表，遍歷當前的英雄表，若發現禁用的流派是英雄需要的，就跳過處理
            # 針對篩選出的英雄，開始計算其得分，而後再進行排序(★:+2, ◎:+2, ◯:+1, △: -3)
            for value in self.hero_input_data:
                is_ban = False
                for banned_skill in banned_skill_list:
                    if banned_skill in value.necessary_skill_set:
                        is_ban = True
                value.cal_current_score(banned_skill_list, is_ban)
            proper_hero_list = sorted(self.hero_input_data, key=lambda x:x.current_score, reverse=True)

            # 將篩選出的英雄清單呈現在打印區
            show_result = ""
            for idx, value in enumerate(proper_hero_list):
                show_result += f"{idx+1}. {value.hero_name}, 分數: {value.current_score}\n"
            self.ui.print_result_window.setText(show_result)
            return 