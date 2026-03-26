class User:
    def __init__(self,userid,username,email,password):
        self.userid=userid
        self.username=username
        self.email=email
        self.password=password
        self.habits=[]
class Habit:
    def __init__(self,habitid,userid,name,frequency,status,timestamp):
        self.habitid=habitid
        self.userid=userid
        self.name=name
        self.frequency=frequency
        self.status=status
        self.timestamp=timestamp
        self.reminders=[]
        self.journals=[]
        self.rewards=[]
class Reminder:
    def __init__(self,reminderid,habitid,time):
        self.reminderid=reminderid
        self.habitid=habitid
        self.time=time
class Journal:
    def __init__(self,journalid,habitid,note,mood):
        self.journalid=journalid
        self.habitid=habitid
        self.note=note
        self.mood=mood
class Reward:
    def __init__(self,rewardid,habitid,points):
        self.rewardid=rewardid
        self.habitid=habitid
        self.points=points