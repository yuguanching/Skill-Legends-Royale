


class HeroProfile:
    def __init__(self, hero_name:str, skill_set:dict):
        self.hero_name = hero_name
        self.skill_set = skill_set
        self.necessary_skill_set = list()
        self.build_necessary_skill_set()
        self.current_score : int = 0

    def build_necessary_skill_set(self):
        for key, value in self.skill_set.items():
            if value == "★":
                self.necessary_skill_set.append(key)

    def cal_current_score(self, banned_skill_list: list, is_ban:bool):
        self.current_score : int = 0
        # 特殊加成
        if self.hero_name == "地精工匠":
            if "護盾流" not in banned_skill_list and "易傷流" not in banned_skill_list:
                self.current_score +=2
        elif self.hero_name == "星界法師":
            if "護盾流" in banned_skill_list and "冰凍流" in banned_skill_list and "生命流" in banned_skill_list:
                self.current_score +=3
        for key, value in self.skill_set.items():
            if key in banned_skill_list:
                continue
            match value:
                case '★':
                    self.current_score+=2
                case '◎':
                    self.current_score+=5
                case '◯':
                    self.current_score+=1                
                case '△':
                    self.current_score-=3
        if is_ban:
            self.current_score -=100