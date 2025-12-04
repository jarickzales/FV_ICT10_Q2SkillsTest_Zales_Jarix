from pyscript import document, display
#each dict dictates what to display when a specific club is chosen
science = {  
    'Club' : 'Science',
    'Date' : 'Tuesdays (3:00pm - 4:00pm), Fridays (2:00pm - 3:00pm)',
    'Location' : 'Room 404',
    'Club Moderator' : 'Ms. Maramag'
    }

math = {  
    'Club' : 'Math',
    'Date' : 'Monday (2:30pm - 4:30pm)',
    'Location' : 'Room 404',
    'Club Moderator' : 'Mr. Gabuya'
    }

socsci = {  
    'Club' : 'Social Science',
    'Date' : 'Tuesdays (3pm - 4pm), Thursdays (3pm - 4pm)',
    'Location' : 'Room 410',
    'Club Moderator' : 'Mr. Lim'
    }

marching = {  
    'Club' : 'Marching band',
    'Date' : 'Monday - Wednesday (3pm - 4:30pm)',
    'Location' : '6th Floor',
    'Club Moderator' : 'Mr. Alumno'
    }

bball = {  
    'Club' : 'Basketball Varsity',
    'Date' : 'Monday (3pm - 5pm)',
    'Location' : 'Quadrangle',
    'Club Moderator' : 'Mr. Ruiz'
    }

vball = {  
    'Club' : 'Volleyball Varsity',
    'Date' : 'Wednesday (3pm - 5pm)',
    'Location' : 'Quadrangle',
    'Club Moderator' : 'Mr. Ruiz'
    }

def info (e): #this activates when the button in the html file is clicked
    club = str(document.getElementById('club').value)

    if club == 'sci': #the whole purpose of this is to check if the condition is true
        
        msg = f"""Club : {science['Club']}
            Date : {science['Date']}
            Location : {science['Location']}
            Club Moderator : {science['Club Moderator']}
            """
        
        display(msg, target="result")
    
    if club == 'math':

        msg = f"""Club : {math['Club']}
            Date : {math['Date']}
            Location : {math['Location']}
            Club Moderator : {math['Club Moderator']}
            """
        
        display(msg, target="result")

    if club == 'socsci':

        msg = f"""Club : {socsci['Club']}
            Date : {socsci['Date']}
            Location : {socsci['Location']}
            Club Moderator : {socsci['Club Moderator']}
            """
        
        display(msg, target="result")
    
    if club == 'marching':

        msg = f"""Club : {marching['Club']}
            Date : {marching['Date']}
            Location : {marching['Location']}
            Club Moderator : {marching['Club Moderator']}
            """
        
        display(msg, target="result")
    
    if club == 'bball':

        msg = f"""Club : {bball['Club']}
            Date : {bball['Date']}
            Location : {bball['Location']}
            Club Moderator : {bball['Club Moderator']}
            """
        
        display(msg, target="result")

    if club == 'vball': 

        msg = f"""Club : {vball['Club']}
        Date : {vball['Date']}
        Location : {vball['Location']}
        Club Moderator : {vball['Club Moderator']}
        """
        
        
        display(msg, target="result")
    