class Developer:
    def __init__(self, name, role, company, location, skills, bio):
        self.name = name
        self.role = role
        self.company = company
        self.location = location
        self.skills = skills
        self.bio = bio

    def summary(self):
        return f'{self.name} es {self.role} en {self.company}.'