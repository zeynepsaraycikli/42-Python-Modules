class Plant:
    def __init__(self,name:str,height:float,age_day:int):
        self.name = name
        self.height = height
        self.age_day = age_day

    def show(self)->None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_day} days old")

def ft_plant_growth()->None:
    rose = Plant("Rose",25.0,30)
    first=rose.height
    for i in range(1,8):
        print(f"===Day {i} ===")
        rose.show()
        rose.height+=0.8
        rose.age_day+=1

    last=rose.height
    growth = round(last-first,1)
    print(f"Growth this week: {growth}cm")
if __name__ == "__main__":
    ft_plant_growth()