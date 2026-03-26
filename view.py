class HabitView:
    def show_user(self,user):
        print("UserID:",user.userid)
        print("Username:",user.username)
        print("Email:",user.email)
    def show_habit(self,habit):
        print("HabitID:",habit.habitid)
        print("HabitName:",habit.name)
        print("Frequency:",habit.frequency)
        print("Completed:",habit.status)
        print("Timestamp:",habit.timestamp)
    def show_reminder(self,reminder):
        print("ReminderID:",reminder.reminderid)
        print("ReminderTime:",reminder.time)
    def show_journal(self,journal):
        print("JournalID:",journal.journalid)
        print("Note:",journal.note)
        print("Mood:",journal.mood)
    def show_points(self,points):
        print("Points:",points)
    def show_rate(self,rate):
        print("CompletionRate:",rate)