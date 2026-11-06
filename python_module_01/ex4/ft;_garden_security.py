class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name=name
        self._height=height
        self._age = age


    def get_height(self)->float:
        return self._height

    def get_age(self)->int:
        return self._age

    def set_height(self, height: float)->None:
        if height < 0:
            print(f"{self.name}:  Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {int(height)}cm"if height.is_integer() else f"Height updated: {height}cm")
            
    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

def ft_garden_security()->None:
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose.name}: {rose.get_height():.1f}cm, {rose.get_age()} days old")

    rose.set_height(25.0)
    rose.set_age(30)

    rose.set_height(-5.0)

    rose.set_age(-2)

    print(f"Current state: {rose.name}: {rose.get_height():.1f}cm, {rose.get_age()} days old")
    

if __name__ == "__main__":
    ft_garden_security()