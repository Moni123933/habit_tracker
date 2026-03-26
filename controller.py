from datetime import datetime
from model import User,Habit,Reminder,Journal,Reward
class HabitController:
    def __init__(self):
        self.users=[]
        self.habits=[]
        self.reminders=[]
        self.journals=[]
        self.rewards=[]
    def create_user(self,userid,username,email,password):
        user=User(userid,username,email,password)
        self.users.append(user)
        return user
    def create_habit(self,habitid,userid,name,frequency):
        timestamp=datetime.now()
        habit=Habit(habitid,userid,name,frequency,False,timestamp)
        self.habits.append(habit)
        for user in self.users:
            if user.userid==userid:
                user.habits.append(habit)
        return habit
    def mark_complete(self,habitid):
        for habit in self.habits:
            if habit.habitid==habitid:
                habit.status=True
                return True
        return False
    def add_reminder(self,reminderid,habitid,time):
        reminder=Reminder(reminderid,habitid,time)
        self.reminders.append(reminder)
        for habit in self.habits:
            if habit.habitid==habitid:
                habit.reminders.append(reminder)
        return reminder
    def add_journal(self,journalid,habitid,note,mood):
        journal=Journal(journalid,habitid,note,mood)
        self.journals.append(journal)
        for habit in self.habits:
            if habit.habitid==habitid:
                habit.journals.append(journal)
        return journal
    def add_reward(self,rewardid,habitid,points):
        reward=Reward(rewardid,habitid,points)
        self.rewards.append(reward)
        for habit in self.habits:
            if habit.habitid==habitid:
                habit.rewards.append(reward)
        return reward
    def get_user_habits(self,userid):
        result=[]
        for habit in self.habits:
            if habit.userid==userid:
                result.append(habit)
        return result
    def get_completion_rate(self,userid):
        total=0
        completed=0
        for habit in self.habits:
            if habit.userid==userid:
                total+=1
                if habit.status:
                    completed+=1
        if total==0:
            return 0
        return completed/total
    def get_total_points(self,habitid):
        total=0
        for reward in self.rewards:
            if reward.habitid==habitid:
                total+=reward.points
        return total