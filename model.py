class StudentMarksModel:

    def __init__(self):
        self.hours = [1, 2, 3, 4, 5, 6, 7, 8]
        self.marks = [20, 28, 35, 43, 50, 58, 65, 73]

        n = len(self.hours)

        mean_x = sum(self.hours) / n
        mean_y = sum(self.marks) / n

        numerator = sum(
            (x - mean_x) * (y - mean_y)
            for x, y in zip(self.hours, self.marks)
        )

        denominator = sum(
            (x - mean_x) ** 2 for x in self.hours
        )

        self.slope = numerator / denominator
        self.intercept = mean_y - self.slope * mean_x

    def predict(self, study_hours):
        prediction = self.intercept + self.slope * study_hours
        return round(max(0, min(100, prediction)), 2)


model = StudentMarksModel()