import json
import os
from datetime import date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORAGE_PATH = os.path.join(BASE_DIR, 'tasks.json')


class Task:
    def __init__(self, id, title, text, start_date, end_date):
        self.id = id
        self.title = title
        self.text = text
        self.start_date = start_date
        self.end_date = end_date

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'text': self.text,
            'start_date': self.start_date.isoformat(),
            'end_date': self.end_date.isoformat(),
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data['id'],
            title=data['title'],
            text=data['text'],
            start_date=date.fromisoformat(data['start_date']),
            end_date=date.fromisoformat(data['end_date']),
        )


class TaskStorage:
    def __init__(self, filepath=STORAGE_PATH):
        self.filepath = filepath

    def load(self):
        if not os.path.exists(self.filepath):
            return []
        with open(self.filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [Task.from_dict(item) for item in data]

    def save(self, tasks):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([t.to_dict() for t in tasks], f, ensure_ascii=False, indent=2)

    def get_all(self):
        return self.load()

    def add(self, title, text, start_date, end_date):
        tasks = self.load()
        new_id = max((t.id for t in tasks), default=0) + 1
        tasks.append(Task(new_id, title, text, start_date, end_date))
        self.save(tasks)

    def delete(self, task_id):
        tasks = [t for t in self.load() if t.id != task_id]
        self.save(tasks)
