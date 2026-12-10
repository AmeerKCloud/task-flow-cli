# entry point, menu loop, user I/O

# ______________ Objective:
# A CLI app where users add tasks, mark them done, track recurring habits, and 
# save/load their data to a file — with a small stats report at the end

# ______________ Core functionalities
# Add tasks — give it a title and a priority (low/medium/high). ✅
# Add recurring tasks — same as above, but tagged with a frequency (daily/weekly), so they behave a little differently from a normal one-off task. ✅
# List tasks — see everything, or just what's pending vs. completed. ✅
# Mark tasks done — updates the task's internal state. ✅
# View stats — completion percentage, counts, and a couple of small computed numbers. ✅
# Random extras — a motivational quote, or a shuffle feature to "surprise" you with what to work on next.
# Persistence — saves to a file on exit, loads from it on startup, so your list survives between sessions.

# TODO:
# Currently working on Part 3 — Data & Logic: 11, 12, 13, & 14 (see 'taskflow_project_spec' doc in google drive).


from tasks import Task, RecurringTask
from task_utils import PrintMenu, PRIORITY_WEIGHTS, clean_title, create_task, filter_tasks, sort_priority, get_stats, format_task_line, print_task, shuffle_tasks, validate_input, validate_priority, file_handling, random_motivational_quote
import os

print_menus = PrintMenu()

MAX_TASKS = 20      #⬅️ Blocks "Add task" once the 'all_tasks' list is twenty task-object list-items full

#⬇️ Loads & holds all tasks currently stored within 'data.txt'.
stored_data_tasks = []

#⬇️ Store all tasks as a list of Task/RecurringTask objects inside program.
all_tasks = []

total_completed = 0         #⬅️ Tally of total number of tasks completed anytime a task is marked done.

#⬇️ Main 'main.py' program from here onwards:

def print_all_tasks_summary(all_tasks):
    """Recieves the 'all_tasks' list; calculates & prints the # & % 
    of tasks completed from the current list of task objects as well as the odd or even."""

    completed_count, percent_done, streak_score, is_even = get_stats(all_tasks=all_tasks)   #⬅️ 'is_even' contains bool True or False based on if amount_completed is even or ordd num.

    print(f"\n# of tasks completed: {completed_count}")
    print(f"Percentage completed: {percent_done}")
    print(f"Your streak score: {streak_score}")
    print(f"Is amount completed even? {is_even}")

def print_single_task_summary(task):
    print(f"\nTitle:    {task.title}   ({type(task.title).__name__})")      #⬅️'.__name__ an attribute which provides only the name of the data-type without any '<class 'str'>'.
    print(f"Done:     {task.done}    ({type(task.done).__name__})")
    print(f"Weight:   {PRIORITY_WEIGHTS[task.priority]}        ({type(PRIORITY_WEIGHTS[task.priority]).__name__})")

def total_marked_done():
    """
    Increments 'total_completed' every time a task is marked done.
    Accumulates & tracks total # of tasks completed over the life 
    of this program.
    """
    global total_completed
    total_completed += 1
    return total_completed


if os.path.exists("data.txt"):                  #⬅️ Checks for the data files existence upon program initiation; prevents 'FileNotFoundError' on first time program run, b4 any data file created.
    
    """The code within this 'if-else' statement is all to do with reading
    & reloading already saved/stored data from a 'data.txt' file."""

    with open(file="data.txt") as f:
        for line in f:                                  #⬅️ Loop over the file one line at a time; each line is a string ending in "\n". See 📝[6] in notes section for deep explanation.

            clean_string = line.strip()                 #⬅️📝[6] Removes any spaces on either side of, & new lines from, a string extracted from lines of data within file. A error-causing blank line becomes "".

            if clean_string == "":                      #⬅️📝[6] If the line in clean_string is a blank line (which causes error, program crashes)...
                continue                                #⬅️📝[6] ...then skip that line using 'continue', move on to loop next line.

            string_list = clean_string.split("|")       #⬅️📝[6] Splits a single string line into a several string text-fields at a given character() here '|'), excludes '|', now 'string_list' is a list of all these strings.
            
            if len(string_list) != 5:                   #⬅️📝[6] Every valid line has exactly 5 fields (marker, title, priority, done, frequency). If one doesnt, then this 'if' sttmnt is True.
                continue                                #⬅️📝[6] Skip damaged lines instead of crashing on a missing field

            #⬇️ The rest of my existing code continues from here: build a Task or RecurringTask from string_list.

            if string_list[0] == "one":
                if string_list[3] == "True":
                    one_time_task = Task(title=string_list[1], priority=string_list[2], done=True)
                else:
                    one_time_task = Task(title=string_list[1], priority=string_list[2])
                stored_data_tasks.append(one_time_task)
            else:
                if string_list[3] == "True":
                    habitual_task = RecurringTask(title=string_list[1], priority=string_list[2], done=True, frequency=string_list[4])
                else:
                    habitual_task = RecurringTask(title=string_list[1], priority=string_list[2], frequency=string_list[4])
                stored_data_tasks.append(habitual_task)

        for task in stored_data_tasks:
            if task.done == True:
                total_marked_done()                         #⬅️ Whatever saved tasks in 'data.txt' have already been marked done as True, when reloaded into program, the 'total_completed' is also reloaded.

        already_completed = total_completed                                     #⬅️ 'already_completed' contains the total # of tasks stored in data.txt that are already marks done.
        print(f"Total # of tasks already completed: {already_completed}")       #⬅️🧪 For testing purposes, delete in final code.

        all_tasks = stored_data_tasks.copy()        #⬅️ '.copy()' returns a duplicate of the original list being copied & creates new list. Original list not affected by any changes to new list.
        stored_length = len(stored_data_tasks)      #⬅️ This is the total # of all task objects currently read from 'data.txt' file.
else:
    stored_length = 0
    already_completed = 0

#⬇️ Part 2 — Menu & User Interaction: 4. Build while loop menu that keeps running until user exits [While Loop]
while True:

    print_menus.menu_1()

    menu_1_user_choice = validate_input(input("Choose one numerical option:\n"), print_menus.menu_1_choices_numbered)

    #⬇️ Part 2 — Menu & User Interaction: 5. Inside the loop, use if/elif/else to branch on the user's menu choice. [If/Elif/Else, Conditionals]
    if menu_1_user_choice == False:
        continue                       #⬅️ 'continue': if False, skip everything below, go re-print the menu and ask again
    elif menu_1_user_choice == 1:

        if len(all_tasks) < MAX_TASKS:

            #⬇️ Part 2 — Menu & User Interaction: 6. Use input() to collect task title, priority, and frequency. [User Inputs]
            title_input = clean_title(input("Enter task title:\n"))
            if not title_input or '|' in title_input:
                print("Cannot leave task title field blank or use '|' in title. Try again.")
                continue
            priority_input = input("Enter one of the following (low/medium/high priority):\n").strip().lower()  #⬅️ '.strip()' removes spaces.

            if priority_input != "":                                #⬅️ If priority input is not an empty string, then this code bloc gets triggered.
                if not validate_priority(priority_input):
                    print("Priority must be low, medium, or high")
                    continue                                            #⬅️ 'continue' takes back to main menu.

            while True:
                print_menus.menu_1a()
                task_type = validate_input(input("Choose one numerical option:\n"), print_menus.menu_1a_choices_numbered)

                if not task_type:
                    continue
                elif task_type == 1:
                    one_time_task = create_task(title = title_input, priority = priority_input)      #⬅️ If 'priority_input' not empty strng & matches allowed options, then it is assigned to priority parameter in 'Task' class.
                    all_tasks.append(one_time_task)
                    break
                elif task_type == 2:
                    while True:
                        frequency = input("Enter 'D' for Daily, or 'W' for Weekly:\n").lower().strip()
                        if frequency not in ["d", "w"]:
                            print("Please only enter one of the choices provided.")
                        else:
                            break
                    habitual_task = create_task(title = title_input, priority = priority_input, frequency = frequency)
                    all_tasks.append(habitual_task)
                    break

        else:
            print(f"You have reached your limit of {MAX_TASKS} pending tasks. Complete some tasks before adding more.")

    elif menu_1_user_choice == 2:
        if all_tasks:
            while True:
                print_menus.menu_2()
                view_tasks_type = validate_input(input("Choose one numerical option:\n"), print_menus.menu_2_choices_numbered)

                if view_tasks_type == False:
                    continue
                elif view_tasks_type == 1:

                    #⬇️ Part 2 — Menu & User Interaction: 7. Print a formatted task list using a for loop & f-strings. [For Loop, User Outputs, String Manipulation]
                    for index in range(len(all_tasks)):
                        print_task(task=all_tasks[index], task_index=index)

                elif view_tasks_type == 2:
                    done_tasks = filter_tasks(tasks=all_tasks, done=True)   #⬅️ 'done_tasks' list contains all tasks marked 'done'.
                    for index in range(len(done_tasks)):
                        print_task(task=done_tasks[index], task_index=index)
                elif view_tasks_type == 3:
                    incomplete_tasks = filter_tasks(tasks=all_tasks)
                    for index, task in enumerate(incomplete_tasks):                             #⬅️[3] 'enumerate()' is more effecient than 'range(len(my_list))'
                        print(format_task_line(task=task, task_index=index))
                elif view_tasks_type == 4:
                    while True:
                        print_menus.menu_2a()
                        priority_order = validate_input(input("Choose one numerical option:\n"), print_menus.menu_2a_choices_numbered)

                        if not priority_order:
                            continue

                        if priority_order == 1:
                            sorted_by_priority = sort_priority(all_tasks=all_tasks, reverse=True)
                            for index in range(len(sorted_by_priority)):
                                print_task(task=sorted_by_priority[index], task_index=index)
                        elif priority_order == 2:
                            sorted_by_priority = sort_priority(all_tasks=all_tasks)
                            for index in range(len(sorted_by_priority)):
                                print_task(task=sorted_by_priority[index], task_index=index)
                        else:
                            break
                elif view_tasks_type == 5:
                    shuffle_tasks(tasks=all_tasks)
                    print("Your tasks have been shuffled.")
                else:
                    break
        else:
            print("You currently have no tasks to show.")

    elif menu_1_user_choice == 3:
        if all_tasks:
            title_input = input("Enter task title:\n").lower().strip()
            priority_input = input("Enter one of the following (low/medium/high priority):\n").lower()
            if priority_input == "":
                priority_input = "medium"
            frequency_input = input("Enter 'D' for Daily, 'W' for Weekly, or 'O' for one-time:\n").lower().strip() #⬅️ 'O' not provided choice, doesnt match, loop moves onto 1-time task.
            count_down = len(all_tasks)

            
            for task in all_tasks:
                if hasattr(task, "frequency"):
                    print(task.frequency)             #⬅️🧪 For testing purposes; delete in final version.
                    if task.title == title_input and task.priority == priority_input and task.frequency == frequency_input:
                        if task.done == False:
                            task.mark_done()
                            total_marked_done()
                            print(f"Hurray! 🥳 You just completed the following task Title: {task.title}, Priority: {task.priority}, Frequency: {task.frequency}! 🎉\n")
                            random_motivational_quote()
                            break
                        else:
                            print(f"You've already completed a task with these attributes.")
                            break
                    else:
                        count_down -= 1         #⬅️ If the task doesnt match, counter counts down.
                else:
                    """This 'else' should target task objects without a 'frequency'' attribute if user chooses to leave the frequency field empty."""
                    if task.title == title_input and task.priority == priority_input:
                        if task.done == False:
                            task.mark_done()
                            total_marked_done()
                            print(f"Hurray! 🥳 You just completed the following task Title:{task.title}, Priority: {task.priority}, Frequency: one time task! 🎉\n")
                            random_motivational_quote()
                            break
                        else:
                            print(f"You've already completed this task.")
                            break
                    else:
                        count_down -= 1
                if count_down == 0:
                    print("Sorry. No task matching those attributes exists.")
        else:
            print("You currently have no tasks.")
    elif menu_1_user_choice == 4:
        if all_tasks:
            while True:
                print_menus.menu_3()
                view_stat_type = validate_input(input("Choose one numerical option:\n"), print_menus.menu_3_choices_numbered)

                if view_stat_type == False:
                    continue
                elif view_stat_type == 1:
                    print_all_tasks_summary(all_tasks=all_tasks)
                elif view_stat_type == 2:
                    title_input = input("Enter task title:\n").lower().strip()
                    priority_input = input("Enter one of the following (low/medium/high priority):\n").lower()
                    if priority_input == "":
                        priority_input = "medium"
                    frequency_input = input("Enter 'D' for Daily, 'W' for Weekly, or 'O' for one-time:\n").lower().strip()

                    if frequency_input not in ["d", "w"]:
                        frequency_input = ""

                    found = False                                         #⬅️ Tracks whether any task matched

                    for task in all_tasks:
                        task_frequency = getattr(task, "frequency", "")   #⬅️ "" for one-time tasks

                        if task.title == title_input and task.priority == priority_input and task_frequency == frequency_input:
                            found = True

                            #⬇️ Part 8  — Strings, Types, Integers: 28. Print a summary showing the primitive type of at least 3 different pieces of task data.
                            print_single_task_summary(task=task)

                            break                                         #⬅️ Stop once the matching task is handled

                    if not found:                                         #⬅️ Runs only after checking every task
                        print("Sorry. No task matching those attributes exists.")

                elif view_stat_type == 3:
                    incomplete_tasks = filter_tasks(tasks=all_tasks)
                    for index, task in enumerate(incomplete_tasks[:3]):              #⬅️ Accesses & prints ur next 3 incomplete tasks. Starts @ 0, counts upwards until 3, excluding 3.
                        print(format_task_line(task=task, task_index=index))
                elif view_stat_type == 4:
                    completed_tasks = filter_tasks(tasks=all_tasks, done=True)
                    for index, task in enumerate(completed_tasks[-5:]):              #⬅️ Accesses & prints ur last 5 completed tasks. Counts down backwads -5 from the end of list.
                        print(format_task_line(task=task, task_index=index))
                else:
                    break
        else:
            print("You currently have no tasks.")

    elif menu_1_user_choice == 5:                   #⬅️ This choice exits the program; saves any newly created task objects, saves reloaded ones, or none if none were created.

        if os.path.exists(path="data.txt"):
            with open(file="data.txt", mode="w") as f:      #⬅️ Clears file 'data.txt' b4 writing extracted/new data in order to prevent duplicate data.
                pass

        """The code within this 'elif' bloc past this comment is sifting for duplicate task objects via comparing their attributes. 
        After removing the duplicates from the 'all_tasks' list, all of the task objects are written to the 'data.txt' file."""

        if not all_tasks:
            """If the program is running for the 1st time, & data.txt file doesn't exist, & user didn't creat any task objects; this 'if' sttmnt is triggered."""
            print("You currently have no tasks.")
            break

        elif len(all_tasks) > stored_length:                #⬅️ If the length of all_tasks is greater than the length of stored_tasks, this means new tasks were added.
            if stored_data_tasks:                         #⬅️ If the stored_data_tasks is NOT an empty list.
                counter = 0
                for stored_task in stored_data_tasks:     #⬅️ Uses each already stored task object as standard to compare all task objects in 'all_tasks' list.
                    for task_a in all_tasks[:]:                   #📝[5] 'all_tasks[:]' Creates a throwaway Copy list of 'all_tasks'. It retains all of the task objects. Any changes made to it don't affect the original 'all_tasks' list & vice versa. See notes for proper explanation.
                        if isinstance(task_a, RecurringTask):              #⬅️ 'isinstance(object, class)' function verifies that task object being iterated over is an instance of RecurringTask class & thus contains 'frequency' attribute. If not, then proceeds to the 'else' bloc.

                            if stored_task.title == task_a.title and stored_task.priority == task_a.priority and getattr(stored_task,"frequency", None) == task_a.frequency:
                                counter += 1
                                if counter > 1:                                                            #⬅️ If counter exceeds 1 means there's duplicate of task object, remove it.
                                    print(f"\nCurrent amount of total tasks: {len(all_tasks)}")  #⬅️🧪 For testing purposes; delete in final version.
                                    all_tasks.remove(task_a)                                                                      #🪲BUG4: FIXED, see bugs section of notes.
                                    print(f"A recurring task with those attributes already exists. NOT saved to data file")
                                    print(f"\nPost-removal amount of total tasks: {len(all_tasks)}")  #⬅️🧪 For testing purposes; delete in final version.
                        else:
                            if stored_task.title == task_a.title and stored_task.priority == task_a.priority:
                                counter += 1
                                if counter > 1:                                                            #⬅️ If counter exceeds 1 means there's duplicate of task object, remove it.
                                    print(f"\nCurrent amount of total tasks: {len(all_tasks)}")  #⬅️🧪 For testing purposes; delete in final version.
                                    all_tasks.remove(task_a)                                                                      #🪲BUG4: FIXED, see bugs section of notes.
                                    print(f"A one-time task with those attributes already exists. NOT saved to data file")
                                    print(f"\nPost-removal amount of total tasks: {len(all_tasks)}")  #⬅️🧪 For testing purposes; delete in final version.

                        for task_b in all_tasks:
                            if isinstance(task_b, RecurringTask):                      #⬅️ This ensures that only a recurring 'task_b' object is compared.
    
                                if task_a.title == task_b.title and task_a.priority == task_b.priority and getattr(task_a, "frequency", None) == task_b.frequency:      #⬅️ if 'task_a' object is a non-recurring task object & doesnt have a 'frequency' attribute, then instead of an AttributeError being triggered & ends the program, 'None' is returned, & this condition is false.
                                    counter += 1
    
                                    if counter > 1:
                                        all_tasks.remove(task_b)
                                        counter = 0
                                        print(f"Task '{task_b.title}' is a duplicate. Not added to data file.")
    
                            else:
                                if task_a.title == task_b.title and task_a.priority == task_b.priority:
                                    counter += 1
    
                                    if counter > 1:
                                        all_tasks.remove(task_b)
                                        counter = 0
                                        print(f"Task '{task_b.title}' is a duplicate. Not added to data file.")

                    counter = 0                         #⬅️ Counter gets reset to 0 for next iteration.

                file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
                break
            else:
                """If currently no stored data tasks exist, & the only task objects are the newly added ones in 'all_tasks'."""

                #[6]📝‼️ I struggled with this section alot, from first outler-loop till the 'break' sttmnt. See notes for explanation of this code. Also see claude's code suggestion.
                #⬇️ For a task object 'task_a' in the copy all_tasks list:
                for task_a in all_tasks[:]:                                        #⬅️ 'all_tasks[:]' A throwaway Copy list of 'all_tasks'. It retains all of the task objects. Any changes made to it don't affect the original 'all_tasks' list.
                    counter = 0
                    for task_b in all_tasks:
                        if isinstance(task_b, RecurringTask):                      #⬅️ This ensures that only a recurring 'task_b' object is compared.

                            if task_a.title == task_b.title and task_a.priority == task_b.priority and getattr(task_a, "frequency", None) == task_b.frequency:      #⬅️ if 'task_a' object is a non-recurring task object & doesnt have a 'frequency' attribute, then instead of an AttributeError being triggered & ends the program, 'None' is returned, & this condition is false.
                                counter += 1

                                if counter > 1:
                                    all_tasks.remove(task_b)
                                    counter = 0
                                    print(f"Task '{task_b.title}' is a duplicate. Not added to data file.")

                        else:
                            if task_a.title == task_b.title and task_a.priority == task_b.priority:
                                counter += 1

                                if counter > 1:
                                    all_tasks.remove(task_b)
                                    counter = 0
                                    print(f"Task '{task_b.title}' is a duplicate. Not added to data file.")

                file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
                break

        elif total_completed > already_completed:
            """This 'elif' bloc only executes if the # of total tasks completed increased from previous tally of already_completed tasks.
            No new tasks need to have been created. Only their completion attribute changes."""
            file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
            newly_completed = total_completed - already_completed
            print(f"You completed {newly_completed} tasks this session.\n")
            random_motivational_quote()
            break

        else:
            """If length of 'all_tasks' list has not increased from length of 'stored_length' list, 
            then only rewrite back what already was stored"""
            file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
            print("No new changes made.")
            break                                   #⬅️ Breaks programs main while-loop to exit program
    else:
        print(f"{menu_1_user_choice} is not a option. Try again.")

# Saved to github......

# TODO: PHASE 1: Whats left is (✅=fixed/completed, ⚠️=not clear/is it necessary?, ❌=to be fixed/completed):
# Bugs found by Claude, worst first
#✅ 1 - Add task crashes every time. main.py line 106 calls validate_input() with only one argument, but the function requires two 
#     (the prompt and the list of valid choices). Python raises a TypeError as soon as the user reaches "Task type". If your local 
#     copy differs from what you uploaded, this may already be fixed.
#✅ 2 - Stats summary crashes when there are no tasks. It divides by zero.
#✅ 3 - "Return to main menu" doesn't work in the sort submenu. Choosing option 3 prints the list sorted lowest to highest and keeps 
#     you in the menu. The only way out is closing the program.
#✅ 4 - "Return to main menu" doesn't work in the stats menu either. Option 4 has no branch, so the menu just re-prompts.
#✅ 5 - A blank line in data.txt crashes startup with an IndexError.
#           > This is a file-reading related potential bug.
#✅ 6 - A title containing | corrupts the save file. I saved a task titled a|b. It reloaded with priority b, and sorting then crashed 
#     with a KeyError. A hand-edited bad priority such as urgent crashes the sort the same way.
#✅ 7 - Blank task titles are accepted.
#✅ 8 - A blank frequency on a recurring task silently creates a one-time task. Frequency x is also accepted and shows as "unknown".
#           > Nothing wrong with it defaulting to a one-time task if frequency is left blank.
#           > 🪲 Frequency x is also accepted and shows as "unknown". ✅ This has been fixed.
#✅ 9 - Mark done gives poor feedback. It prints no confirmation and no "not found" message. It also marks every task that shares the title.
#✅ 10 - "No new changes made." prints even when you marked tasks done, although those changes are saved.
#✅ 11 - Duplicate titles are handled inconsistently. A new task matching a stored title shows in your list all session, then is silently 
#      dropped on exit. Two new tasks with the same title both get saved.
#✅ 12 - create_task() raises a KeyError if priority is omitted, although its docstring says it falls back to the default.
#           > priority = kwargs.pop("priority") ⬅️ This was the potential bug waiting to happen: missing a default value for key 'priority' incase 'priority' wouldn't have one, causing program to crash with 'KeyError'.
#               > Remember that '**kwargs' turns any keyword argument into a dict with key-value pairs.
#               > In this case the key would be 'priority' & the value would be whatever the user enters into it.
#               > But if the user enter no value, then this can cause program to crash with 'KeyError'
#           > priority = kwargs.pop("priority", "") ⬅️✅ Corrected, "" as default value for key 'priority' so program doesn't crash.

    # New problems the fixes introduced (all fixed now)
    #✅ > Crash on exit on a first run. With no data.txt and no tasks, exiting raises NameError: already_completed. The variable is only defined inside the if os.path.exists(...) block, so the else branch needs it too. This is the first test on the list (first run, no file), so re-running the list after each fix would have caught it.
    #✅ > Crash in mark done. If you type a frequency for a one-time task, you get AttributeError: 'Task' object has no attribute 'frequency'. The and chain evaluates task.frequency on a plain Task.
    #✅ > Blank priority doesn't match. A task added with a blank priority is stored as medium, but marking it done with a blank priority says "No task matching those attributes."

# TODO: phase 2: Still short of the spec
#✅ - Items 27 and 28 (int-check on the priority weight, printing primitive types) aren't implemented.    ⬅️RESOLVED. Related to menu_2 in main.py & sort_priority() in task_utils
#✅ - random_motivational_quote() is never called.
#✅ - Task.mark_done() is never used, since task.done is set directly.
#✅ - The 20-task limit is hardcoded instead of using MAX_TASKS.
#⚠️ - There's no try/except FileNotFoundError, since you used os.path.exists.       ⬅️ Optional. I didn't use this technique. But see Claudes version where it is used.
#✅ - The README is out of date: it omits tasks.py.

# TODO: PHASE 3 Fix three things first, then make the final copy.
#✅ - Item 28 isn't implemented. The spec asks for "a summary showing the primitive type of at least 3 pieces of task data," and nothing in the code prints types. Your log marks it ✅ because of item 27, which you did finish. The easiest place is the "View summary" screen: print type() of a task's title, its done flag, and a priority weight.
# - The stray print(task.frequency) on line 216 shows to users. Marking any task done prints a lone d or w first. That's debug code and has to go.
# - Duplicate new tasks are still saved when stored data exists (details below). This is optional but worth fixing.
#   > Half fixed, and my last review missed this. Duplicates are caught when there's no data file and when a new task 
#     matches a stored one. But if stored data exists and you add two identical new tasks, both get saved. I only tested 
#     that case with no data file. The loop that compares stored tasks against everything else never compares new tasks to 
#     each other. The seen-list version in your notes handles every case in one pass.

# Smaller leftovers (none are blockers)
# Mark done: the priority prompt uses .lower() without .strip(), so medium with a trailing space finds no match.
# The completion message shows Frequency: w instead of weekly.
# Adding a task and marking another done in one session prints no "completed this session" line. The data is saved correctly.
# Item 21's literal try/except FileNotFoundError isn't used. Your os.path.exists() handles the first-run case and works, and your validate_input() already demonstrates try/except. It's your call, as you decided.
# Requirements

# 27 of 28 items are done. Item 28 is the only miss. Items 26 (clean_title) and 21 deviate slightly from the wording but meet their purpose.

# The final copy
# Do the cleanup in a copy and keep your annotated version, since the notes are a useful study record.

# Remove from the copy
# Debug prints on lines 98, 216, 294, 297, 302, 305.
# The TODO block, the bug log, the notes, and Reserve Code 1–3 (about 40% of the file is comments).
# practice_main.py, __pycache__, and your test data.txt. Put data.txt in .gitignore, since the program creates it.

# Keep or add
# Short docstrings. clean_title, random_motivational_quote, and shuffle_tasks have none.
# The README, which now lists tasks.py. Adding a "how to run" line would help.

# Run the checklist once more on the cleaned copy, since deleting lines is where accidental breakage happens.

# IMPORTANT: Concepts I need to expand on/ practice more:
# - lambda
# - **kwargs
# - args
# - .count() method
# - enumerate() class
# - isinstance()        > returns True or False is specific obj is an instance of specific class.
# - hasattr()           > Checks to see if a class obj has a specific attribute.
# - getattr()           > Retrieves said attribute value of class obj.


#___________________________________________________________📝 All Notes Until Next Line ______________________________________________________________

# NOTE:
#📝[1] lambda: a small, unnamed function in a single line, right where you need it, 
# instead of writing a full def block somewhere else in your file and giving it a name.
#   - Are meant to stay small and disposable.
#   - Almost always as a quick, throwaway function passed into another function that expects 
#     one — situations where writing a full named def elsewhere would be overkill for something 
#     used exactly once, right here.
#   - There's no explicit return keyword, because a lambda is always just one expression that gets 
#     evaluated and handed back. 
#   - You typically don't even store it in a variable; you just write it directly at the spot where 
#     a function is expected as an argument.

#📝[2] range(len(my_list)): len() gives you the count (eg 4), and then range() takes that count & converts 
# it into a sequence of valid indices (0 through 3) — because range(4) always means "give me 4 numbers, starting from 0."

#📝[3] enumerate(): It does automatically behind the scenes what range(len(my_list)) do.

#📝[4] isinstance() is a built-in function that checks whether an object is an instance of a given class (or type). It returns True or False.

#📝[5] all_tasks[:] is a slice of, or a throwaway Copy list of 'all_tasks'. It retains all of the task objects. 
# Any changes made to it don't affect the original 'all_tasks' list & vice versa. 
# The loop walks through that copy, while all_tasks.remove(task) changes only the original. The copy never shifts, so the loop sees every item.
# The task objects aren't duplicated, only the list that holds them. Both lists point to the same Task objects, so remove(task) finds 
# and removes the right one. list(all_tasks) and all_tasks.copy() do the same thing.

#📝[6] The ppurpose of the code within this 'else' bloc is to remove any duplicate task-objects from the all_tasks list while a 'data.txt' 
# file has not been created yet & not 'stored_data_tasks' exists; only those recently created.
# - 1st & outer for-loop 'for task_a in all_tasks[:]:' iterates through copy of actual 'all_tasks' list; both copy & actual list tap into same list-item task objects.
#       > 'counter' var is set to 0 & will increment by 1 anytime a task object with matching attributes are detected.
# - 2nd & inner for-loop iterates through the original & actual 'all_tasks' list, comparing them to the objects in the copy list.
#       > Using outer 'if-else' logic block to detect whether a task-object is a recurring-task object or not (one-time task-object)
#       > Nested inner 'if-if' logic blocs to detect whether the attributes of the two task-objects being compared match.
#           > If attributes match, counter increments by 1 integer point. As long as counter <= 1, it is not a duplicate.
#       > Once counter exceeds 1, indicating duplicate object, the duplicate task-object is removed from the actual 'all_tasks' list.
#       > counter is reset to 0.
#       > The loops continue until all task_objects have been compared & any duplicates have been removed from the actual 'all_tasks' list.

# - ⬇️ Claude's suggested solution code for this section (more effecient than mine, skips counter entirely), with explainer notes:
#       > The core logic in one sentence: the first time a key appears, the task is kept; any later task with the same key is skipped, 
#         so the original is always spared and only the duplicates are dropped.

# unique_tasks = []   #⬅️ New list that will hold only the first copy of each task
# seen = []           #⬅️ Remembers the "fingerprint" (key) of every task already kept

# for task in all_tasks:   #⬅️ Go through every task in the original list, one at a time
#     key = (isinstance(task, RecurringTask), task.title, task.priority, getattr(task, "frequency", None))
#     #⬆️ Builds a tuple that defines what "the same task" means:
#     #  - isinstance(...)               -> True/False, keeps one-time and recurring tasks from matching each other
#     #  - task.title, task.priority     -> the attributes that must match to count as a duplicate
#     #  - getattr(task, "frequency", None) -> frequency for recurring tasks; None for one-time tasks (no AttributeError)

#     if key in seen:   #⬅️ Has a task with this exact key already been kept?
#         print(f"Task '{task.title}' is a duplicate. Not added to data file.")   # Yes: tell the user, and skip it
#     else:             #⬅️ No: this is the first task with this key
#         seen.append(key)             #⬅️ Remember the key so later copies are recognized as duplicates
#         unique_tasks.append(task)    #⬅️ Keep this task in the cleaned list

# all_tasks[:] = unique_tasks   #⬅️ Replace the contents of the ORIGINAL all_tasks list with the cleaned list (same list object, new contents)

# file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
# #⬆️ Calls your helper to write the cleaned list to data.txt; mode="w" overwrites the file so it holds only unique tasks

#📝[6] How the lines work together
# - strip() runs first on purpose. A blank line is "\n" before stripping, which isn't equal to "", so the blank check only works after the newline is removed.
# - Both 'continue' statements go back to the top of the for loop. Neither one stops the loop, so loading carries on with the remaining lines.
#   > 'continue' means "stop working on this line of the file and go straight to the next one."
#       > A for loop runs its indented block once per line. When Python reaches continue, it abandons the rest of the block
#         for that pass and returns to the top of the loop, where it picks up the next line. The loop itself keeps running.
#       > For a normal line, the if is False, 'continue' never runs, and the line is processed as usual.
#       > For a blank line, the if is True and 'continue' runs. Everything below it is skipped for that line, including split() 
#         and the string_list[3] lookup that was crashing. Python then fetches the next line.
#       > So the blank line gets thrown away, and the remaining tasks still load.
# - The len(string_list) != 5 check comes after split() because the field count only exists once the line has been split. It is the optional guard. The blank-line check alone fixes the crash.

#________________________________________________________________ Notes end here _________________________________________________________________


#_______________________________________________________________ 🪲 BUGS & Errors ________________________________________________________________

# ⚠️BUG1a FIXED: 'with open(..., mode="w")' should be out of loop otherwise previous line in 'data.txt' will be erased & overwritten by next 
# task-object everytime the loop runs & the file is opened.
# - Solution: open once b4 loop, then every loop writes the new task data line.

# ⚠️BUG3 RESOLVED: Whenever i add a new task, then shuffle the 'all_tasks' list, and then select option 5 'exit' in the main menu, the program thinks 
# the new task is an old task that already exists in data.txt and thus triggers the print statement 'Task 'climbing' already exists. NOT added to data file'. 
# Find out why this is happening and fix it.
# - 'all_tasks = stored_data_tasks' ❌: This doesn't copy the list. It gives the same list a second name, so anything added to all_tasks is also in stored_data_tasks
#   > 1: You add a task, such as climbing, and it goes into new_tasks.
#   > 2: Line 124 extends all_tasks with new_tasks, which also puts climbing in stored_data_tasks.
#   > 3: When you exit, lines 194-198 check each new task against stored_data_tasks. 
#   > 4: climbing finds itself there, so counter goes above 0 and the "already exists" message prints.
#       - Why the task still gets saved:
#           > The message is right that line 203 skips the append, but the task is already in stored_data_tasks from step 2. 
#             The loop at line 206 then writes everything in that list to data.txt, including climbing.
# - 'all_tasks = stored_data_tasks.copy()' ✅: --> The fix:
#   > Assign a copy of stored tasks to the all_task list using '.copy()' mthod without altering the original 'stored_data_tasks'.
#   > stored_data_tasks then only contains what was loaded from the file, so the duplicate check works and a real duplicate won't 
#     be saved. Marking a task done still works because both lists point to the same task objects.

# ⚠️BUG4 FIXED: Potetial Bug indicated by Claude Code ( Made changes, needs testing now, FIXED & WORKS NOW.):
# Lines 246 and 252 remove items from all_tasks while the loop is iterating over it. Removing from a list mid-loop makes the loop skip 
# the item right after the removed one, so some duplicates won't be caught. Loop over a throwaway copy (for task in all_tasks[:]:) or build a new 
# list of tasks to keep.


#_______________________ Reserve Code 1 ________________________:

    # elif user_choice == 5:
    #     if new_tasks:
    #         if os.path.exists("data.txt") and stored_data_tasks:          #⬅️ If the data file already exists & data stores in list, read the file.
    #             for task in new_tasks:
    #                 counter = 0
    #                 for stored_task in stored_data_tasks:                #⬅️ For task object in stored tasks in data file list.
    #                     if task.title == stored_task.title:        #⬅️ If task-object title matches a stored-task-object title already stored in data.txt file...
    #                         counter += 1                           #⬅️ Than counter increases.

    #                 if counter > 0:
    #                     print(f"Task '{task.title}' already exists. NOT added to data file")
    #                 else:
    #                     stored_data_tasks.append(task)

    #             with open(file="data.txt", mode="w") as f:            #⬅️ mode="w" means write. BUG#1a: Resolved, see notes.
    #                 for stored_task in stored_data_tasks:
    #                     if isinstance(stored_task, RecurringTask):                   #⬅️[4] isinstance() checks whether an object is an instance of a given class (or type); returns True or False.
    #                         marker = "recurring"
    #                         frequency = stored_task.frequency
    #                     else:
    #                         marker = "one"
    #                         frequency = ""
    #                     string_list = [marker, stored_task.title, stored_task.priority, str(stored_task.done), frequency]
    #                     data_string = "|".join(string_list)
    #                     f.write(data_string + "\n")
    #         else:
    #             with open(file="data.txt", mode="w") as f:               #⬅️ Else If the data file doesnt already exist, write/create the file.
    #                 for task in new_tasks:
    #                     if isinstance(task, RecurringTask):                   #⬅️[4] isinstance() checks whether an object is an instance of a given class (or type); returns True or False.
    #                         marker = "recurring"
    #                         frequency = task.frequency                   #⬅️ 'Daily' or 'Weekly' frequency.
    #                     else:
    #                         marker = "one"
    #                         frequency = ""
    #                     string_list = [marker, task.title, task.priority, str(task.done), frequency]
    #                     data_string = "|".join(string_list)
    #                     f.write(data_string + "\n")
    #         break
    #     else:
    #         with open(file="data.txt", mode="w") as f:            #BUG#1a: Resolved, see notes.
    #             for stored_task in stored_data_tasks:
    #                 if isinstance(stored_task, RecurringTask):
    #                     marker = "recurring"
    #                     frequency = stored_task.frequency
    #                 else:
    #                     marker = "one"
    #                     frequency = ""
    #                 string_list = [marker, stored_task.title, stored_task.priority, str(stored_task.done), frequency]
    #                 data_string = "|".join(string_list)
    #                 f.write(data_string + "\n")
    #             print("No new changes made.")
    #         break
    # else:
    #     print(f"{user_choice} is not a option. Try again.")



#_______________________ Reserve Code 2 ________________________:

            # if task_type == 1:
            #     if priority_input == "":                                             #⬅️ if empty strng input in 'priority_input', 'Task' class then assigns default "medium".
            #         one_time_task = Task(title=title_input)
            #     else:
            #         one_time_task = Task(title=title_input, priority=priority_input)      #⬅️ If 'priority_input' not empty strng & matches allowed options, then it is assigned to priority parameter in 'Task' class.
            #     all_tasks.append(one_time_task)                                        #⬅️ Add new task object to both 'new' & 'all' tasks lists.
            # elif task_type == 2:
            #     frequency = input("Enter 'D' for Daily, or 'W' for Weekly:\n").lower()
            #     if priority_input == "":                                            #⬅️ if empty strng input in 'priority_input', 'RecurringTask' class then assigns default "medium".
            #         habitual_task = RecurringTask(title=title_input, frequency=frequency)
            #     else:
            #         habitual_task = RecurringTask(title=title_input, priority=priority_input, frequency=frequency)
            #     all_tasks.append(habitual_task)


#_______________________ Reserve Code 3 ________________________:

    # elif user_choice == 5:

    #     if os.path.exists("data.txt"):                        #⬅️⚠️ Is this necessarry? If the data file already exists & data stores in list, read the file.
    #         with open(file="data.txt", mode="w") as f:      #⬅️ Clears file 'data.txt' b4 writing extracted/new data in order to prevent duplicate data.
    #             pass

    #         if len(all_tasks) > stored_length:                #⬅️ If the length of all_tasks is greater than the length of stored_tasks, this means new tasks were added.
    #                 counter = 0
    #                 for stored_task in stored_data_tasks:     #⬅️ Uses each already stored task object as standard to compare all task objects in 'all_tasks' list.
    #                     for task in all_tasks:
    #                         if stored_task.title == task.title:
    #                             counter += 1
    #                             if counter > 1:                                                            #⬅️ If counter exceeds 1 means there's duplicate of task object, remove it.
    #                                 print(f"Task '{task.title}' already exists. NOT added to data file")
    #                                 all_tasks.remove(task)
    #                     counter = 0                         #⬅️ Counter gets reset to 0 for next iteration.

    #                 file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
    #         else:
    #             """If length of 'all_tasks' list has not increased from length of 'stored_length' list, 
    #             then only rewrite back what already was stored"""
    #             file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
    #             print("No new changes made.")
    #             break                                   #⬅️ Breaks programs main while-loop to exit program

    #     else:
    #         file_handling(file_name="data.txt", task_list=all_tasks, task_class=RecurringTask, mode="w")
    #     break                                                                                               #⬅️ Breaks programs main while-loop to exit program
    # else:
    #     print(f"{user_choice} is not a option. Try again.")