def initialize():
    '''Initializes the global variables needed for the simulation.
    Note: this function is incomplete, and you may want to modify it'''
    
    global cur_hedons, cur_health

    global cur_time
    global cur_activity
    global last_activity, last_activity_duration
    
    global last_finished
    global bored_with_stars
    global cur_star, cur_star_activity
    global star_offering_time

    global last_tired_time

    global run_cur_hedon_rate, rest_cur_hedon_rate, textbooks_cur_hedon_rate
    global total_running_time
    
    cur_hedons = 0
    cur_health = 0
    cur_activity = None
    
    cur_star = None
    cur_star_activity = None
    bored_with_stars = False
    
    last_activity = None
    last_activity_duration = 0

    # calculate total running time (seeing if there is previous running times accumulated)
    total_running_time = 0

    # the last time when the user ran / carried textbook
    last_tired_time = -1500
    cur_time = 0
    
    last_finished = -1000

    # to support most_fun_activity_minute
    run_cur_hedon_rate = 0
    rest_cur_hedon_rate = 0
    textbooks_cur_hedon_rate = 0

    # list for star offering time
    star_offering_time = []         
   
def perform_activity(activity, duration):
    global cur_time
    global cur_activity, last_activity

    # updates the current activity
    cur_activity = activity

    if activity == "running":
        run(activity, duration)
    elif activity == "textbooks":
        textbooks(activity, duration)
    elif activity == "resting":
        resting(activity, duration)
    else: 
        # anything not in any of the three above categories will be ignored
        # no modification to hedon and health points
        pass

    # updates the current time to the time user finishes the activity
    cur_time += duration

def resting(activity, duration):
    """
    For the resting activity, initialize some variables
    No update for health points and hedon points
    Assume no stars will be given for resting 
    Inputs: activity --string; duration --integer;
    Returns: None
    """
    global last_activity, last_activity_duration
    global cur_star, cur_star_activity
    global total_running_time

    # ------- update --------- #
    last_activity = activity                # updates the current activity -- "resting" -- as the last acitivity
    last_activity_duration = duration       # updates the duration of current activity

    # -------- initialization ---------- #
    cur_star = None             # set star offering to None
    cur_star_activity = None    # set star acitivity to None
    total_running_time = 0      # sets total running time to zero

def textbooks(activity, duration):
    global cur_health, cur_hedons
    global cur_time, last_tired_time, total_running_time
    global last_activity_duration, last_activity
    global cur_star, cur_star_activity
    global total_running_time

    # ------ Health Points Update ------- #
    cur_health += 2 * duration

    # ------ Hedon Points Update -------- #
    calc_textbook_hedon_points(activity, duration)

    # ------- update --------- #
    last_tired_time = cur_time + duration   # updates the last tired time to when user finishes using textbook
    last_activity = activity                # updates the current activity -- "textbook" -- as the last acitivity
    last_activity_duration = duration       # updates the duration of current activity

    # -------- initialization ---------- #
    cur_star = None             # set star offering to None  
    cur_star_activity = None    # set star acitivity to None
    total_running_time = 0       # resets total running time to zero

def calc_textbook_hedon_points(activity, duration):
    """calculate the current hedon for textbook
    input: duration -- integer
    returns: none"""
    global cur_hedons

    if tired():                         # user is tired
        cur_hedons -= 2 * duration
    else:                               # user is not tired
        if duration <= 20:
            cur_hedons += 1 * duration
        elif duration > 20:
            cur_hedons += (20 - 1 * (duration - 20))
    
    if star_can_be_taken(activity):
        star_hedon_bonus(duration)              # updates the current hedon with star bonuses

# -------------- running related functions --------------
def run(activity, duration):
    """
    For the running activity, update current health points, hedon points, as well as variables in initialization
    Inputs: activity --string; duration --integer;
    Returns: None
    """
    global cur_health, cur_hedons
    global cur_time, last_tired_time, total_running_time
    global last_activity_duration, last_activity
    global cur_star, cur_star_activity

    # ------ Health Points Update ------- #
    if last_activity == "running":
        cur_health += (calc_run_health_points(total_running_time + duration) - calc_run_health_points(total_running_time))   # updating health point
        total_running_time += duration                                                                                       # accumulated running time
    else:
        total_running_time = duration
        cur_health += calc_run_health_points(total_running_time)

    # ------ Hedon Points Update -------- #
    calc_run_hedon_points(activity, duration)      

    # ------- update --------- #
    last_tired_time = cur_time + duration   # updates the last tired time to when user finishes running
    last_activity = activity                # updates the current activity -- "running" -- as the last acitivity
    last_activity_duration = duration       # updates the duration of current activity

    # -------- initialization ---------- #
    cur_star = None             # set star offering to None  
    cur_star_activity = None    # set star acitivity to None

def calc_run_hedon_points(activity, duration):
    """calculate the current hedon for running
    input: duration -- integer
    returns: none"""
    global cur_hedons

    if tired():                         # user is tired
        cur_hedons -= 2 * duration
    else:                               # user is not tired
        if duration <= 10:
            cur_hedons += 2 * duration
        elif duration > 10:
            cur_hedons += (20 - 2 * (duration - 10))
    
    if star_can_be_taken(activity):
        star_hedon_bonus(duration)              # updates the current hedon with star bonuses

def calc_run_health_points(duration):
    """calculate health points of running based on the number value
    accepts: duration - integer
    returns: calculated local health points - integer"""

    local_health = 0

    if duration <= 180: 
        # 3HP/min for up to 180 min
        local_health += 3 * duration
    else: 
        # 1HP/min for running more than 180 min
        local_health += 540 + 1 * (duration - 180)

    return local_health

# -------------- globally used functions --------------
def tired():
    """determine whether player is tired
    accepts: 0 arguments
    returns: True - tired, or False - not tired"""

    if (cur_time - last_tired_time) > 120:  # player is no longer tired
        return False
    else:  # player is still tired
        return True

def offer_star(activity):
    """
    accepts: User's current activity "string"
    updates current star = true
    updates current star activity 
    no returns
    """
    global cur_star, cur_star_activity

    cur_star = True
    cur_star_activity = activity

    # updates the bored with stars list, list contains only integers
    star_offering_time.append(cur_time)

def bored_stars():
    """Update the bored with stars bool, determine whether user is bored yet"""
    global bored_with_stars

    if bored_with_stars == True:
        pass                                        # user already bored with stars, no modification
    elif len(star_offering_time) < 3:
        bored_with_stars = False                    # not 3 stars have been offered yet, not bored with stars
    else:
        star_time_difference = star_offering_time[-1] - star_offering_time[-3]
        if star_time_difference < 120:
            bored_with_stars = True                # user had 3 stars within 2h, bored with stars
        else:
            bored_with_stars = False

def star_can_be_taken(activity):
    """determines whether 
    1) user has a star
    2) if have a star, does it match with current activity
    accepts: activity -string
    returns: True - using star; False - not using star"""

    # checks if bored with stars with the function
    bored_stars()

    # using bored_with_stars bool, determine whether star can be take
    if bored_with_stars == True:
        return False        # user can no longer use star
    elif cur_star == None:
        return False        # user cannot use star as no star is offered
    else:                   # user has gotten a star AND not bored with stars
        if cur_star_activity == activity:
            return True     # star can be used
        else: 
            return False

def star_hedon_bonus(duration):
    """Calculate the bonus headon points by using the star, and add it to current hedon points
    Input: duration -- integer
    Returns: none"""
    global cur_hedons

    if duration <= 10:                  # user does activity less than 10 min
        cur_hedons += 3 * duration
    else:                               # user does acitivity more than 10 min, hedon maxed out for star usage
        cur_hedons += 30 

def get_cur_hedons():
    """Returns number of hedons user accumulated so far"""
    return cur_hedons
    
def get_cur_health():
    """Returns number of health points user accumulated so far"""
    return cur_health

def most_fun_activity_minute():
    
    """Find the most fun activity for the next minute
    input: 0 arguments
    output: returns the name of the most fun activity --string"""

    # initialization
    next_run_hedon = 0
    next_textbook_hedon = 0
    next_rest_hedon = 0

    # checks whether user is tired, and updates the hedon value
    if tired():
        next_run_hedon += -2
        next_textbook_hedon += -2
    else:       # user not tired
        next_run_hedon += 2         # it is equal to two as we only want the next minuit hedon value
        next_textbook_hedon += 1    # same logic as above

    # check whether user is using star, and updates the hedon value
    if bored_with_stars == True:
        # does not update hedon value when bored with stars
        pass
    else:                                    # not bored with stars - possible to be using stars
        if star_can_be_taken("running"):     # using stars is True for running
            next_run_hedon += 3
        elif star_can_be_taken("textbooks"): # using stars is True for textbooks
            next_textbook_hedon += 3

    most_fun_activity = find_max_variable(running=next_run_hedon, textbooks=next_textbook_hedon, resting=next_rest_hedon)
    return most_fun_activity
    
def find_max_variable(**kwargs):
    """Find the variable name corresponding to the maximum hedon value
    Input: allows variable number of named arguments to be passed
    Output: returns the maximum value in the dictionary"""
    return max(kwargs, key=kwargs.get)   

        
if __name__ == '__main__':
    initialize()

    perform_activity("running", 30)
    print(get_cur_hedons())            # -20 = 10 * 2 + 20 * (-2)             # Test 1
    print(get_cur_health())            # 90 = 30 * 3                          # Test 2 
    print(most_fun_activity_minute())  # resting                              # Test 3
    perform_activity("resting", 30)    
    offer_star("running")              
    print(most_fun_activity_minute())  # running                              # Test 4
    perform_activity("textbooks", 30)  
    print(get_cur_health())            # 150 = 90 + 30*2                      # Test 5
    print(get_cur_hedons())            # -80 = -20 + 30 * (-2)                # Test 6
    offer_star("running")
    perform_activity("running", 20)
    print(get_cur_health())            # 210 = 150 + 20 * 3                   # Test 7
    print(get_cur_hedons())            # -90 = -80 + 10 * (3-2) + 10 * (-2)   # Test 8
    perform_activity("running", 170)
    print(get_cur_health())            # 700 = 210 + 160 * 3 + 10 * 1         # Test 9
    print(get_cur_hedons())            # -430 = -90 + 170 * (-2)              # Test 10
    
    