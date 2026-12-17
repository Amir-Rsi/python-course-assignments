"""
Created on Sat Dec 12 21:52:25 2026

@author: Amir Rasuli
Assignment #5
"""

import math

def distance_to_target(drone_position,target_position):
    distance = math.dist(drone_position, target_position)
    return int(distance * 100) / 100

def distance_to_target_pythagoras(drone_position,target_position):
    distance_to_target = math.sqrt ((target_position[0] - drone_position[0])**2 + (target_position[1] - drone_position[1])**2)
    return "distance to target: ", int(distance_to_target * 100) / 100  


def Estimated_flight_time(distance, speed):
    try:
        if speed <=0 :
            raise ValueError ("the speed can not be 0 or less!")
        return int(distance/speed * 100)/100
    except (ValueError, TypeError) as e:
        print (e)
        
       
       
def Required_full_minutes(Estimated_flight_time):
    return math.ceil(Estimated_flight_time)


def Completed_full_minutes(Estimated_flight_time):
    return math.floor(Estimated_flight_time)

def search_area (search_radius):
    try:
        if search_radius <= 0:
            raise ValueError ("the speed can not be 0 or less!")
        else:
            return int((math.pi * math.pow(search_radius, 2))*100)/100
    except (ValueError, TypeError) as e:
        print (e)


  
def flight_angle(angle):
    return int(math.radians(angle)*100)/100

def Horizontal_speed(speed, flight_angle):
    return int(speed * math.cos(flight_angle)*100)/100

def Vertical_speed(speed, flight_angle):
    return int(speed * math.sin(flight_angle)*100)/100

#=================================================================================
#=================================================================================
#=================================================================================

drone_data = {
    "drone_position": [2, 3],
    "target_position": [8, 7],
    "speed": 2.5,
    "search_radius": 3,
    "flight_angle" : 30
}

def Drone_Navigation_system(drone_data):
    drone_position = drone_data["drone_position"]
    target_position = drone_data["target_position"]
    speed = drone_data["speed"]
    search_radius = drone_data["search_radius"]
    angle = drone_data["flight_angle"]
    
    distance = distance_to_target(drone_position, target_position)
    flight_time = Estimated_flight_time(distance, speed)
    RequiredFulMinutes = Required_full_minutes(flight_time)
    CompletedFullMinutes = Completed_full_minutes(flight_time)
    Srarch_area = search_area (search_radius)
    Flight_Angle = flight_angle(angle)
    HorizontalSpeed = Horizontal_speed(speed, Flight_Angle)
    VerticalSpeed = Vertical_speed(speed, Flight_Angle)
    return { 
        "title" : "==== Drone Navigation System ====",
        "Distance to target: " : f"{distance} km",
        "Estimated flight time: " : f"{flight_time} minutes",
        "Required full minutes: " : f"{RequiredFulMinutes} minutes",
        "Completed full minutes: " : f"{CompletedFullMinutes} minutes",
        "search area: " : f"{Srarch_area} km2",
        "Flight angle: " : f"{Flight_Angle} radians",
        "Horizontal speed: " : f"{HorizontalSpeed} km/min",
        "Vertical speed: " : f"{VerticalSpeed} km/min"
        }

v = Drone_Navigation_system(drone_data)
print(v)