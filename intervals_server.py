import requests
from fastmcp import FastMCP
from typing import Optional, List, Dict, Any

# Create an MCP server
mcp = FastMCP("intervals")

BASE_URL = "https://intervals.icu"
API_KEY = None
ATHLETE_ID = None

@mcp.tool()
def set_credentials(api_key: str, athlete_id: str):
    """Sets the API key and athlete ID for the session."""
    global API_KEY, ATHLETE_ID
    API_KEY = api_key
    ATHLETE_ID = athlete_id
    return "Credentials set."

def make_request(method, endpoint, **kwargs):
    """Helper function to make requests to the Intervals.icu API"""
    headers = {
        "Accept": "application/json",
    }
    
    auth = None
    if API_KEY:
        auth = ("API_KEY", API_KEY)

    if 'headers' in kwargs:
        headers.update(kwargs.pop('headers'))

    url = f"{BASE_URL}{endpoint}"
    
    try:
        response = requests.request(method, url, headers=headers, auth=auth, **kwargs)
        response.raise_for_status()
        if response.status_code == 204:
            return None
        if 'application/json' in response.headers.get('Content-Type', ''):
            return response.json()
        elif 'text/plain' in response.headers.get('Content-Type', ''):
            return response.text
        else:
            return response.content
    except requests.exceptions.RequestException as e:
        try:
            error_details = e.response.json()
            return {"error": str(e), "details": error_details}
        except (ValueError, AttributeError):
            return {"error": str(e), "raw_response": e.response.text if e.response else "No response"}
@mcp.tool(name='getSharedEvent')
def getSharedEvent(id: int):
    """Get a shared event (e.g. race)
    :param id: 
    """
    endpoint = f"/api/v1/shared-event/{id}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateSharedEvent')
def updateSharedEvent(id: int, requestBody: Dict[str, Any]):
    """Update a shared event (e.g. race)
    :param id: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/shared-event/{id}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteSharedEvent')
def deleteSharedEvent(id: int):
    """Delete a shared event (e.g. race)
    :param id: 
    """
    endpoint = f"/api/v1/shared-event/{id}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='showWorkout')
def showWorkout(workoutId: int):
    """Get a workout
    :param workoutId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts/{workoutId}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateWorkout')
def updateWorkout(workoutId: int, requestBody: Dict[str, Any]):
    """Update a workout
    :param workoutId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts/{workoutId}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteWorkout')
def deleteWorkout(workoutId: int, others: Optional[bool] = None):
    """Delete a workout (and optionally others added at the same time if the workout is on a plan)
    :param workoutId: 
    :param others: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts/{workoutId}"
    params = {}
    json_data = None
    if others is not None:
        params["others"] = others
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='getRecord')
def getRecord(date: str):
    """Get wellness record for date (local ISO-8601 day)
    :param date: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/wellness/{date}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateWellness')
def updateWellness(date: str, requestBody: Dict[str, Any]):
    """Update the wellness record for the date (ISO-8601)
    :param date: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/wellness/{date}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='updateWellnessBulk')
def updateWellnessBulk(requestBody: Dict[str, Any]):
    """Update an array of wellness records all for the same athlete
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/wellness-bulk"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='updateWellness_1')
def updateWellness_1(requestBody: Dict[str, Any]):
    """Update a wellness record, id is the day (ISO-8601)
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/wellness"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='uploadWellness')
def uploadWellness(requestBody: Dict[str, Any], ignoreMissingFields: Optional[bool] = None):
    """Upload wellness records in CSV format as multipart/form-data
    :param ignoreMissingFields: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/wellness"
    params = {}
    json_data = None
    if ignoreMissingFields is not None:
        params["ignoreMissingFields"] = ignoreMissingFields
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='getWeatherConfig')
def getWeatherConfig():
    """Get the athlete's weather forecast configuration
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/weather-config"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateWeatherConfig')
def updateWeatherConfig(requestBody: Dict[str, Any]):
    """Update the athlete's weather forecast configuration
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/weather-config"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='getAthleteTrainingPlan')
def getAthleteTrainingPlan():
    """Get the athlete's training plan
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/training-plan"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateAthletePlan')
def updateAthletePlan(requestBody: Dict[str, Any]):
    """Change the athlete's training plan
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/training-plan"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='getAthleteRoute')
def getAthleteRoute(route_id: int, includePath: Optional[bool] = None):
    """Get a route for an athlete
    :param route_id: 
    :param includePath: Include latlngs for the route GPS path
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/routes/{route_id}"
    params = {}
    json_data = None
    if includePath is not None:
        params["includePath"] = includePath
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateAthleteRoute')
def updateAthleteRoute(route_id: int, requestBody: Dict[str, Any]):
    """Update a route for an athlete
    :param route_id: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/routes/{route_id}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='updateReminder')
def updateReminder(gearId: str, reminderId: int, reset: bool, snoozeDays: int, requestBody: Dict[str, Any]):
    """Update a reminder
    :param gearId: 
    :param reminderId: 
    :param reset: 
    :param snoozeDays: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}/reminder/{reminderId}"
    params = {}
    json_data = None
    if reset is not None:
        params["reset"] = reset
    if snoozeDays is not None:
        params["snoozeDays"] = snoozeDays
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteReminder')
def deleteReminder(gearId: str, reminderId: int):
    """Delete a reminder
    :param gearId: 
    :param reminderId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}/reminder/{reminderId}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='updateGear')
def updateGear(gearId: str, requestBody: Dict[str, Any]):
    """Update a gear or component
    :param gearId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteGear')
def deleteGear(gearId: str):
    """Delete a gear or component
    :param gearId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='updatePlanWorkouts')
def updatePlanWorkouts(folderId: int, oldest: int, newest: int, requestBody: Dict[str, Any]):
    """Update a range of workouts on a plan. Currently only hide_from_athlete can be changed
    :param folderId: 
    :param oldest: 
    :param newest: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders/{folderId}/workouts"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='listFolderSharedWith')
def listFolderSharedWith(folderId: int):
    """List athletes that the folder or plan has been shared with
    :param folderId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders/{folderId}/shared-with"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateFolderSharedWith')
def updateFolderSharedWith(folderId: int, requestBody: Dict[str, Any]):
    """Add/remove athletes from the share list for the folder
    :param folderId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders/{folderId}/shared-with"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='updateFolder')
def updateFolder(folderId: int, requestBody: Dict[str, Any]):
    """Update a workout folder or plan
    :param folderId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders/{folderId}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteFolder')
def deleteFolder(folderId: int):
    """Delete a workout folder or plan including all workouts
    :param folderId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders/{folderId}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='showEvent')
def showEvent(eventId: int):
    """Get an event
    :param eventId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/{eventId}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateEvent')
def updateEvent(eventId: int, requestBody: Dict[str, Any]):
    """Update an event
    :param eventId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/{eventId}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteEvent')
def deleteEvent(eventId: int, others: Optional[bool] = None, notBefore: Optional[str] = None):
    """Delete an event from an athlete's calendar
    :param eventId: 
    :param others: If true then other events added at the same time are also deleted
    :param notBefore: Do not delete other events on the calendar before this local date (ISO-8601)
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/{eventId}"
    params = {}
    json_data = None
    if others is not None:
        params["others"] = others
    if notBefore is not None:
        params["notBefore"] = notBefore
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteEventsBulk')
def deleteEventsBulk(requestBody: Dict[str, Any]):
    """Delete events from an athlete's calendar by id or external_id
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/bulk-delete"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='updateEvents')
def updateEvents(oldest: str, newest: str, requestBody: Dict[str, Any]):
    """Update all events for a date range at once. Only hide_from_athlete and athlete_cannot_edit can be updated
    :param oldest: Local date (ISO-8601) of oldest event to update
    :param newest: Local date (ISO-8601) of newest event to update (inclusive)
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='createEvent')
def createEvent(requestBody: Dict[str, Any]):
    """Create an event on the athlete's calendar
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteEvents')
def deleteEvents(oldest: str, category: List, newest: Optional[str] = None, createdById: Optional[str] = None):
    """Delete a range of events from the athlete's calendar
    :param oldest: Local date (ISO-8601) of oldest event to delete
    :param newest: Local date (ISO-8601) of newest event to delete (inclusive, default is all future events)
    :param createdById: If provided only events created by this athlete (created_by_id field) are deleted
    :param category: Comma separated list of event categories to delete (e.g. WORKOUT)
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if createdById is not None:
        params["createdById"] = createdById
    if category is not None:
        params["category"] = category
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='getCustomItem')
def getCustomItem(itemId: int):
    """Get a custom item
    :param itemId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item/{itemId}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateCustomItem')
def updateCustomItem(itemId: int, requestBody: Dict[str, Any]):
    """Update a custom item
    :param itemId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item/{itemId}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteCustomItem')
def deleteCustomItem(itemId: int):
    """Delete a custom item
    :param itemId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item/{itemId}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='updateCustomItemIndexes')
def updateCustomItemIndexes(requestBody: Dict[str, Any]):
    """Re-order custom items
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item-indexes"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='applyCurrentPlanChanges')
def applyCurrentPlanChanges():
    """Apply any changes from the athlete's current plan to the athlete's calendar
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/apply-plan-changes"
    params = {}
    json_data = None
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='getAthlete')
def getAthlete():
    """Get the athlete with sportSettings and custom_items
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateAthlete')
def updateAthlete(requestBody: Dict[str, Any]):
    """Update an athlete
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='applyToActivities')
def applyToActivities(athleteId: str, id: str):
    """Apply sport settings to matching activities (updates zones), done asynchronously
    :param athleteId: 
    :param id: 
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings/{id}/apply"
    params = {}
    json_data = None
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='getSettings_1')
def getSettings_1(athleteId: str, id: str):
    """Get sport settings by id or activity type e.g. Run, Ride etc.
    :param athleteId: 
    :param id: 
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings/{id}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateSettings')
def updateSettings(athleteId: str, id: str, recalcHrZones: bool, requestBody: Dict[str, Any]):
    """Update sport settings by id or activity type e.g. Run, Ride etc.
    :param athleteId: 
    :param id: 
    :param recalcHrZones: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings/{id}"
    params = {}
    json_data = None
    if recalcHrZones is not None:
        params["recalcHrZones"] = recalcHrZones
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteSettings')
def deleteSettings(athleteId: str, id: int):
    """Delete sport settings
    :param athleteId: 
    :param id: 
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings/{id}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='listSettings')
def listSettings(athleteId: str):
    """List sport settings for the athlete
    :param athleteId: 
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateSettingsMulti')
def updateSettingsMulti(athleteId: str, recalcHrZones: bool, requestBody: Dict[str, Any]):
    """Update multiple sport settings
    :param athleteId: 
    :param recalcHrZones: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings"
    params = {}
    json_data = None
    if recalcHrZones is not None:
        params["recalcHrZones"] = recalcHrZones
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='createSettings')
def createSettings(athleteId: str, requestBody: Dict[str, Any]):
    """Create settings for a sport with default values
    :param athleteId: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='updateAthletePlans')
def updateAthletePlans(requestBody: Dict[str, Any]):
    """Change training plans for a list of athletes
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/athlete-plans"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='splitInterval')
def splitInterval(id: str, splitAt: int):
    """Split an interval
    :param id: 
    :param splitAt: Index to split interval at
    """
    endpoint = f"/api/v1/activity/{id}/split-interval"
    params = {}
    json_data = None
    if splitAt is not None:
        params["splitAt"] = splitAt
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='updateInterval')
def updateInterval(id: str, intervalId: int, requestBody: Dict[str, Any]):
    """Update/create an interval
    :param id: 
    :param intervalId: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/activity/{id}/intervals/{intervalId}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='getIntervals')
def getIntervals(id: str):
    """Get activity intervals
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/intervals"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateIntervals')
def updateIntervals(id: str, requestBody: Dict[str, Any], all: Optional[bool] = None):
    """Update intervals for an activity
    :param id: 
    :param all: Any existing intervals are replaced, otherwise a merge is done
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/activity/{id}/intervals"
    params = {}
    json_data = None
    if all is not None:
        params["all"] = all
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteIntervals')
def deleteIntervals(id: str, requestBody: Dict[str, Any]):
    """Delete intervals
    :param id: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/activity/{id}/delete-intervals"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivity')
def getActivity(id: str, intervals: Optional[bool] = None):
    """Get an activity
    :param id: 
    :param intervals: Include interval data
    """
    endpoint = f"/api/v1/activity/{id}"
    params = {}
    json_data = None
    if intervals is not None:
        params["intervals"] = intervals
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='updateActivity')
def updateActivity(id: str, requestBody: Dict[str, Any]):
    """Update activity
    :param id: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/activity/{id}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("PUT", endpoint, params=params, json=json_data)

@mcp.tool(name='deleteActivity')
def deleteActivity(id: str):
    """Delete an activity
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)

@mcp.tool(name='createSharedEvent')
def createSharedEvent(requestBody: Dict[str, Any], linkToEventId: Optional[int] = None):
    """Create a shared event (e.g. race)
    :param linkToEventId: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/shared-event"
    params = {}
    json_data = None
    if linkToEventId is not None:
        params["linkToEventId"] = linkToEventId
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadWorkout')
def downloadWorkout(ext: str, requestBody: Dict[str, Any]):
    """Convert a workout to .zwo (Zwift), .mrc, .erg or .fit
    :param ext: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/download-workout{ext}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='createMultipleWorkouts')
def createMultipleWorkouts(requestBody: Dict[str, Any]):
    """Create multiple new workouts in a folder or plan in the athlete's workout library
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts/bulk"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='listWorkouts')
def listWorkouts():
    """List all the workouts in the athlete's library
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='createWorkout')
def createWorkout(requestBody: Dict[str, Any]):
    """Create a new workout in a folder or plan in the athlete's workout library
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='replaceGear')
def replaceGear(gearId: str, requestBody: Dict[str, Any]):
    """Retire a component and replace it with a copy with the same reminders etc.
    :param gearId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}/replace"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='createReminder')
def createReminder(gearId: str, requestBody: Dict[str, Any]):
    """Create a new reminder
    :param gearId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}/reminder"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='createGear')
def createGear(requestBody: Dict[str, Any]):
    """Create a new gear or component
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='importWorkoutFile')
def importWorkoutFile(folderId: int, type: str, requestBody: Dict[str, Any], athleteId: Optional[str] = None):
    """Create new workout from .zwo, .mrc, .erg or .fit file in a folder
    :param folderId: 
    :param athleteId: 
    :param type: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders/{folderId}/import-workout"
    params = {}
    json_data = None
    if athleteId is not None:
        params["athleteId"] = athleteId
    if type is not None:
        params["type"] = type
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='listFolders')
def listFolders():
    """List all the athlete's folders, plans and workouts
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='createFolder')
def createFolder(requestBody: Dict[str, Any]):
    """Create a new workout folder or plan
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/folders"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='markEventAsDone')
def markEventAsDone(eventId: int):
    """Create a manual activity to match a planned workout
    :param eventId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/{eventId}/mark-done"
    params = {}
    json_data = None
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='createMultipleEvents')
def createMultipleEvents(requestBody: Dict[str, Any], upsert: Optional[bool] = None):
    """Create multiple events on the athlete's calendar
    :param upsert: Update events with matching external_id and created by the same OAuth application instead of creating new ones
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/bulk"
    params = {}
    json_data = None
    if upsert is not None:
        params["upsert"] = upsert
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='duplicateWorkouts')
def duplicateWorkouts(requestBody: Dict[str, Any]):
    """Duplicate workouts on a plan
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/duplicate-workouts"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='duplicateEvents')
def duplicateEvents(requestBody: Dict[str, Any]):
    """Duplicate one or more events on the athlete's calendar
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/duplicate-events"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadWorkoutForAthlete')
def downloadWorkoutForAthlete(ext: str, requestBody: Dict[str, Any]):
    """Convert a workout to .zwo (Zwift), .mrc, .erg or .fit.
    :param ext: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/download-workout{ext}"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadActivityFitFiles')
def downloadActivityFitFiles(ids: List, power: Optional[bool] = None, hr: Optional[bool] = None):
    """Download zip of Intervals.icu generated activity fit files
    :param power: Include power data
    :param hr: Include heart rate data
    :param ids: Activity id's to download
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/download-fit-files"
    params = {}
    json_data = None
    if power is not None:
        params["power"] = power
    if hr is not None:
        params["hr"] = hr
    if ids is not None:
        params["ids"] = ids
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='updateCustomItemImage')
def updateCustomItemImage(itemId: int, requestBody: Dict[str, Any]):
    """Upload a new image for a custom item as multipart/form-data
    :param itemId: 
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item/{itemId}/image"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='listCustomItems')
def listCustomItems():
    """List custom items (charts, custom fields etc.)
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='createCustomItem')
def createCustomItem(requestBody: Dict[str, Any]):
    """Create a custom item
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/custom-item"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='createManualActivity')
def createManualActivity(requestBody: Dict[str, Any]):
    """Create a manual activity
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities/manual"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivities')
def listActivities(oldest: str, newest: Optional[str] = None, route_id: Optional[int] = None, limit: Optional[int] = None):
    """List activities for a date range in desc date order
    :param oldest: Local ISO-8601 date or date and time e.g. 2019-07-22T16:18:49 or 2019-07-22
    :param newest: Local ISO-8601 date or date and time, defaults to now
    :param route_id: Only return activities on this route
    :param limit: Return at most this many activities 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if route_id is not None:
        params["route_id"] = route_id
    if limit is not None:
        params["limit"] = limit
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='uploadActivity')
def uploadActivity(requestBody: Dict[str, Any], name: Optional[str] = None, description: Optional[str] = None, external_id: Optional[str] = None, paired_event_id: Optional[int] = None):
    """Create new activities from an uploaded file (fit, tcx, gpx or zip or gz of the same) as multipart/form-data
    :param name: Activity name
    :param description: Activity description
    :param external_id: ID of the activity on the system it came from
    :param paired_event_id: Workout to pair with activity
    :param requestBody: The request body.
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities"
    params = {}
    json_data = None
    if name is not None:
        params["name"] = name
    if description is not None:
        params["description"] = description
    if external_id is not None:
        params["external_id"] = external_id
    if paired_event_id is not None:
        params["paired_event_id"] = paired_event_id
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivityMessages')
def listActivityMessages(id: str, sinceId: Optional[int] = None, limit: Optional[int] = None):
    """List all messages (comments) for the activity
    :param id: 
    :param sinceId: 
    :param limit: 
    """
    endpoint = f"/api/v1/activity/{id}/messages"
    params = {}
    json_data = None
    if sinceId is not None:
        params["sinceId"] = sinceId
    if limit is not None:
        params["limit"] = limit
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='sendActivityMessage')
def sendActivityMessage(id: str, requestBody: Dict[str, Any]):
    """Add a message (comment) to an activity
    :param id: 
    :param requestBody: The request body.
    """
    endpoint = f"/api/v1/activity/{id}/messages"
    params = {}
    json_data = None
    json_data = requestBody
    return make_request("POST", endpoint, params=params, json=json_data)

@mcp.tool(name='listPaceDistances')
def listPaceDistances():
    """List pace curve distances
    """
    endpoint = f"/api/v1/pace_distances"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadWorkouts')
def downloadWorkouts(ext: str, oldest: str, newest: str, powerRange: Optional[float] = None, hrRange: Optional[float] = None, paceRange: Optional[float] = None, locale: Optional[str] = None):
    """Download one or more workouts from the athlete's calendar in a zip file
    :param ext: Format: zwo, mrc, erg or fit
    :param oldest: Local date (ISO-8601) of oldest workout
    :param newest: Local date (ISO-8601) of newest workout (inclusive)
    :param powerRange: 
    :param hrRange: 
    :param paceRange: 
    :param locale: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workouts.zip"
    params = {}
    json_data = None
    if ext is not None:
        params["ext"] = ext
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if powerRange is not None:
        params["powerRange"] = powerRange
    if hrRange is not None:
        params["hrRange"] = hrRange
    if paceRange is not None:
        params["paceRange"] = paceRange
    if locale is not None:
        params["locale"] = locale
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listTags')
def listTags():
    """List all tags that have been applied to workouts in the athlete's library
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/workout-tags"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listWellnessRecords')
def listWellnessRecords(ext: str, oldest: Optional[str] = None, newest: Optional[str] = None, cols: Optional[List] = None):
    """List wellness records for date range (use .csv for CSV format)
    :param ext: 
    :param oldest: Local date of oldest record (ISO-8601)
    :param newest: Local date of newest record (ISO-8601), inclusive
    :param cols: Comma separated list of column names to include in CSV (default is all)
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/wellness{ext}"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if cols is not None:
        params["cols"] = cols
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getForecast')
def getForecast():
    """Get weather forecast information
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/weather-forecast"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getSettings')
def getSettings(deviceClass: str):
    """Get the athlete's settings for phone, tablet or desktop
    :param deviceClass: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/settings/{deviceClass}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='checkMerge')
def checkMerge(route_id: int, other_id: int):
    """How similar is this route to another?
    :param route_id: 
    :param other_id: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/routes/{route_id}/similarity/{other_id}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listAthleteRoutes')
def listAthleteRoutes():
    """List routes for an athlete with activity counts
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/routes"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getAthleteProfile')
def getAthleteProfile():
    """Get athlete profile info
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/profile"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getPowerHRCurve')
def getPowerHRCurve(start: str, end: str):
    """Get the athlete's power vs heart rate curve for a date range
    :param start: Starting local date (ISO-8601)
    :param end: Ending local date (ISO-8601), inclusive
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/power-hr-curve"
    params = {}
    json_data = None
    if start is not None:
        params["start"] = start
    if end is not None:
        params["end"] = end
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listAthletePowerCurves')
def listAthletePowerCurves(ext: str, type: str, f1: List, f2: List, f3: List, newest: Optional[str] = None, curves: Optional[List] = None, includeRanks: Optional[bool] = None, subMaxEfforts: Optional[int] = None, now: Optional[str] = None, pmType: Optional[str] = None, filters: Optional[List] = None):
    """List best power curves for the athlete
    :param ext: 
    :param newest: 
    :param curves: Comma separated list of curves to return (default last year)
    :param type: The sport (Ride, Run etc.). If filters is not provided or is blank or does not contain a type filter then activities for the types of the sport matching this parameter are included
    :param includeRanks: 
    :param subMaxEfforts: 
    :param now: Current local date (ISO-8601)
    :param pmType: 
    :param filters: Only consider activities matching all the filters in this list
    :param f1: If set each curve is returned with these filters applied to compare curves
    :param f2: If set each curve is returned with these filters applied to compare curves
    :param f3: If set each curve is returned with these filters applied to compare curves
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/power-curves{ext}"
    params = {}
    json_data = None
    if newest is not None:
        params["newest"] = newest
    if curves is not None:
        params["curves"] = curves
    if type is not None:
        params["type"] = type
    if includeRanks is not None:
        params["includeRanks"] = includeRanks
    if subMaxEfforts is not None:
        params["subMaxEfforts"] = subMaxEfforts
    if now is not None:
        params["now"] = now
    if pmType is not None:
        params["pmType"] = pmType
    if filters is not None:
        params["filters"] = filters
    if f1 is not None:
        params["f1"] = f1
    if f2 is not None:
        params["f2"] = f2
    if f3 is not None:
        params["f3"] = f3
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listAthletePaceCurves')
def listAthletePaceCurves(ext: str, f1: List, f2: List, f3: List, newest: Optional[str] = None, curves: Optional[List] = None, type: Optional[str] = None, includeRanks: Optional[bool] = None, subMaxEfforts: Optional[int] = None, now: Optional[str] = None, gap: Optional[bool] = None, pmType: Optional[str] = None, filters: Optional[List] = None):
    """List best pace curves for the athlete
    :param ext: 
    :param newest: 
    :param curves: Comma separated list of curves to return (default last year)
    :param type: The sport (Ride, Run etc.). If filters is not provided or is blank or does not contain a type filter then activities for the types of the sport matching this parameter are included
    :param includeRanks: 
    :param subMaxEfforts: 
    :param now: Current local date (ISO-8601)
    :param gap: Return gradient adjusted pace curves
    :param pmType: 
    :param filters: Only consider activities matching all the filters in this list
    :param f1: If set each curve is returned with these filters applied to compare curves
    :param f2: If set each curve is returned with these filters applied to compare curves
    :param f3: If set each curve is returned with these filters applied to compare curves
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/pace-curves{ext}"
    params = {}
    json_data = None
    if newest is not None:
        params["newest"] = newest
    if curves is not None:
        params["curves"] = curves
    if type is not None:
        params["type"] = type
    if includeRanks is not None:
        params["includeRanks"] = includeRanks
    if subMaxEfforts is not None:
        params["subMaxEfforts"] = subMaxEfforts
    if now is not None:
        params["now"] = now
    if gap is not None:
        params["gap"] = gap
    if pmType is not None:
        params["pmType"] = pmType
    if filters is not None:
        params["filters"] = filters
    if f1 is not None:
        params["f1"] = f1
    if f2 is not None:
        params["f2"] = f2
    if f3 is not None:
        params["f3"] = f3
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getAthleteMMPModel')
def getAthleteMMPModel(type: str):
    """Get the power model used to resolve %MMP steps in workouts for the athlete
    :param type: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/mmp-model"
    params = {}
    json_data = None
    if type is not None:
        params["type"] = type
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listAthleteHRCurves')
def listAthleteHRCurves(ext: str, f1: List, f2: List, f3: List, newest: Optional[str] = None, curves: Optional[List] = None, type: Optional[str] = None, subMaxEfforts: Optional[int] = None, now: Optional[str] = None, filters: Optional[List] = None):
    """List best heart rate curves for the athlete
    :param ext: 
    :param newest: 
    :param curves: Comma separated list of curves to return (default last year)
    :param type: The sport (Ride, Run etc.). If filters is not provided or is blank or does not contain a type filter then activities for the types of the sport matching this parameter are included
    :param subMaxEfforts: 
    :param now: Current local date (ISO-8601)
    :param filters: Only consider activities matching all the filters in this list
    :param f1: If set each curve is returned with these filters applied to compare curves
    :param f2: If set each curve is returned with these filters applied to compare curves
    :param f3: If set each curve is returned with these filters applied to compare curves
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/hr-curves{ext}"
    params = {}
    json_data = None
    if newest is not None:
        params["newest"] = newest
    if curves is not None:
        params["curves"] = curves
    if type is not None:
        params["type"] = type
    if subMaxEfforts is not None:
        params["subMaxEfforts"] = subMaxEfforts
    if now is not None:
        params["now"] = now
    if filters is not None:
        params["filters"] = filters
    if f1 is not None:
        params["f1"] = f1
    if f2 is not None:
        params["f2"] = f2
    if f3 is not None:
        params["f3"] = f3
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listGear')
def listGear(ext: str):
    """List athlete gear (use .csv for CSV format)
    :param ext: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear{ext}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='calcDistanceEtc')
def calcDistanceEtc(gearId: str):
    """Recalculate gear stats
    :param gearId: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/gear/{gearId}/calc"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listFitnessModelEvents')
def listFitnessModelEvents():
    """List events that influence the athlete's fitness calculation in ascending date order
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/fitness-model-events"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadWorkout_1')
def downloadWorkout_1(eventId: int, ext: str):
    """Download a planned workout in zwo, mrc, erg or fit format
    :param eventId: 
    :param ext: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events/{eventId}/download{ext}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listTags_1')
def listTags_1():
    """List all tags that have been applied to events on the athlete's calendar
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/event-tags"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getAthleteSummary')
def getAthleteSummary(ext: str, start: Optional[str] = None, end: Optional[str] = None, tags: Optional[List] = None):
    """Summary information for followed athletes
    :param ext: 
    :param start: Local date and optional time (ISO-8601) for oldest data to return, default is 6 days ago
    :param end: Local date and optional time (ISO-8601) for newest data to return, default is today
    :param tags: Optional list of athlete tags, only athletes with one of these tags are returned
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/athlete-summary{ext}"
    params = {}
    json_data = None
    if start is not None:
        params["start"] = start
    if end is not None:
        params["end"] = end
    if tags is not None:
        params["tags"] = tags
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listTags_2')
def listTags_2():
    """List all tags that have been applied to the athlete's activities
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activity-tags"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivityPowerCurves')
def listActivityPowerCurves(ext: str, oldest: str, newest: str, filters: Optional[List] = None, secs: Optional[List] = None, type: Optional[str] = None, fatigue: Optional[str] = None):
    """Get best power for a range of durations for matching activities in the date range
    :param ext: 
    :param oldest: Local ISO-8601 date or date and time e.g. 2019-07-22T16:18:49 or 2019-07-22
    :param newest: Local ISO-8601 date or date and time (inclusive)
    :param filters: Only return activities matching all the filters in this list
    :param secs: Optional durations to return (default is all, in seconds comma separated)
    :param type: The sport (Ride, Run etc.). If filters is not provided or is blank or does not contain a type filter then activities for the types of the sport matching this parameter are included. Required if fatigue is used
    :param fatigue: Use kj0 or kj1 to get one of the athlete's predefined fatigued power curves
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activity-power-curves{ext}"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if filters is not None:
        params["filters"] = filters
    if secs is not None:
        params["secs"] = secs
    if type is not None:
        params["type"] = type
    if fatigue is not None:
        params["fatigue"] = fatigue
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivityPaceCurves')
def listActivityPaceCurves(ext: str, oldest: str, newest: str, type: Optional[str] = None, filters: Optional[List] = None, distances: Optional[List] = None, gap: Optional[bool] = None):
    """Get best pace for a range of distances for matching activities in the date range
    :param ext: 
    :param oldest: Local ISO-8601 date or date and time e.g. 2019-07-22T16:18:49 or 2019-07-22
    :param newest: Local ISO-8601 date or date and time (inclusive)
    :param type: The sport (Ride, Run etc.). If filters is not provided or is blank or does not contain a type filter then activities for the types of the sport matching this parameter are included
    :param filters: Only return activities matching all the filters in this list
    :param distances: Distances required (in meters, comma separated)
    :param gap: Return gradient adjusted pace curves
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activity-pace-curves{ext}"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if type is not None:
        params["type"] = type
    if filters is not None:
        params["filters"] = filters
    if distances is not None:
        params["distances"] = distances
    if gap is not None:
        params["gap"] = gap
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivityHRCurves')
def listActivityHRCurves(ext: str, oldest: str, newest: str, filters: Optional[List] = None, secs: Optional[List] = None, type: Optional[str] = None):
    """Get best HR for a range of durations for matching activities in the date range
    :param ext: 
    :param oldest: Local ISO-8601 date or date and time e.g. 2019-07-22T16:18:49 or 2019-07-22
    :param newest: Local ISO-8601 date or date and time (inclusive)
    :param filters: Only return activities matching all the filters in this list
    :param secs: Optional durations to return (default is all, in seconds comma separated)
    :param type: The sport (Ride, Run etc.). If filters is not provided or is blank or does not contain a type filter then activities for the types of the sport matching this parameter are included
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activity-hr-curves{ext}"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if filters is not None:
        params["filters"] = filters
    if secs is not None:
        params["secs"] = secs
    if type is not None:
        params["type"] = type
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='searchForActivitiesFull')
def searchForActivitiesFull(q: str, limit: Optional[int] = None):
    """Search for activities by name or tag, returns full activities
    :param q: Search query, case insensitive name search or exact tag search if it starts with #
    :param limit: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities/search-full"
    params = {}
    json_data = None
    if q is not None:
        params["q"] = q
    if limit is not None:
        params["limit"] = limit
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='searchForActivities')
def searchForActivities(q: str, limit: Optional[int] = None):
    """Search for activities by name or tag, returns summary info
    :param q: Search query, case insensitive name search or exact tag search if it starts with #
    :param limit: 
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities/search"
    params = {}
    json_data = None
    if q is not None:
        params["q"] = q
    if limit is not None:
        params["limit"] = limit
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='searchForIntervals')
def searchForIntervals(minSecs: int, maxSecs: int, minIntensity: int, maxIntensity: int, type: Optional[str] = None, minReps: Optional[int] = None, maxReps: Optional[int] = None, limit: Optional[int] = None):
    """Find activities with intervals matching duration and intensity
    :param minSecs: Min time in seconds
    :param maxSecs: Max time in seconds
    :param minIntensity: Min intensity percentage
    :param maxIntensity: Max intensity percentage
    :param type: Interval type
    :param minReps: Min number of intervals that need to match
    :param maxReps: Max number of intervals that need to match
    :param limit: Max results to return
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities/interval-search"
    params = {}
    json_data = None
    if minSecs is not None:
        params["minSecs"] = minSecs
    if maxSecs is not None:
        params["maxSecs"] = maxSecs
    if minIntensity is not None:
        params["minIntensity"] = minIntensity
    if maxIntensity is not None:
        params["maxIntensity"] = maxIntensity
    if type is not None:
        params["type"] = type
    if minReps is not None:
        params["minReps"] = minReps
    if maxReps is not None:
        params["maxReps"] = maxReps
    if limit is not None:
        params["limit"] = limit
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadActivitiesAsCSV')
def downloadActivitiesAsCSV():
    """Download activities as CSV
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities.csv"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivitiesAround')
def listActivitiesAround(activity_id: str, route_id: Optional[int] = None, limit: Optional[int] = None):
    """List activities before and after another activity in closest first order
    :param activity_id: The activity at the center (not returned in the data set)
    :param route_id: Only return activities on this route (activityId must have this route_id)
    :param limit: Return at most this many activities (default 30)
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/activities-around"
    params = {}
    json_data = None
    if activity_id is not None:
        params["activity_id"] = activity_id
    if route_id is not None:
        params["route_id"] = route_id
    if limit is not None:
        params["limit"] = limit
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listPaceDistancesForSport')
def listPaceDistancesForSport(athleteId: str, id: str):
    """List pace curve distances and best effort defaults for the sport
    :param athleteId: 
    :param id: 
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings/{id}/pace_distances"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listMatchingActivities')
def listMatchingActivities(athleteId: str, id: str):
    """List activities matching the settings
    :param athleteId: 
    :param id: 
    """
    endpoint = f"/api/v1/athlete/{athleteId}/sport-settings/{id}/matching-activities"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivities')
def getActivities(athleteId: str, ids: List, intervals: Optional[bool] = None):
    """Fetch multiple activities by id. Missing activities are ignored
    :param athleteId: 
    :param ids: 
    :param intervals: Include interval data (icu_intervals and icu_groups fields)
    """
    endpoint = f"/api/v1/athlete/{athleteId}/activities/{ids}"
    params = {}
    json_data = None
    if intervals is not None:
        params["intervals"] = intervals
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityWeatherSummary')
def getActivityWeatherSummary(id: str, start_index: Optional[int] = None, end_index: Optional[int] = None):
    """Get activity weather summary information
    :param id: 
    :param start_index: Optional index of first point in activity to use
    :param end_index: Optional index of last point in activity to use (exclusive)
    """
    endpoint = f"/api/v1/activity/{id}/weather-summary"
    params = {}
    json_data = None
    if start_index is not None:
        params["start_index"] = start_index
    if end_index is not None:
        params["end_index"] = end_index
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getTimeAtHR')
def getTimeAtHR(id: str):
    """Get activity time at heart rate data
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/time-at-hr"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityStreams')
def getActivityStreams(id: str, ext: str, types: Optional[List] = None):
    """List streams for the activity
    :param id: 
    :param ext: 
    :param types: Streams required
    """
    endpoint = f"/api/v1/activity/{id}/streams{ext}"
    params = {}
    json_data = None
    if types is not None:
        params["types"] = types
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivitySegments')
def getActivitySegments(id: str):
    """Get activity segments
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/segments"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getPowerVsHR')
def getPowerVsHR(id: str, ext: str):
    """Get activity power vs heart rate data in JSON or CSV (use .csv ext) format
    :param id: 
    :param ext: 
    """
    endpoint = f"/api/v1/activity/{id}/power-vs-hr{ext}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityPowerSpikeModel')
def getActivityPowerSpikeModel(id: str):
    """Get activity power spike detection model
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/power-spike-model"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getPowerHistogram')
def getPowerHistogram(id: str, bucketSize: Optional[int] = None):
    """Get activity power histogram
    :param id: 
    :param bucketSize: Watts per bucket (default 25)
    """
    endpoint = f"/api/v1/activity/{id}/power-histogram"
    params = {}
    json_data = None
    if bucketSize is not None:
        params["bucketSize"] = bucketSize
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityPowerCurve')
def getActivityPowerCurve(id: str, ext: str, fatigue: Optional[str] = None):
    """Get activity power curve in JSON or CSV (use .csv ext) format
    :param id: 
    :param ext: 
    :param fatigue: Use kj0 or kj1 to get one of the athlete's predefined fatigued power curves
    """
    endpoint = f"/api/v1/activity/{id}/power-curve{ext}"
    params = {}
    json_data = None
    if fatigue is not None:
        params["fatigue"] = fatigue
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listActivityPowerCurves_1')
def listActivityPowerCurves_1(id: str, ext: str, types: Optional[List] = None, fatigue: Optional[List] = None):
    """Get activity power curves for one or more streams in JSON or CSV (use .csv ext) format
    :param id: 
    :param ext: 
    :param types: Comma separated list of streams required (default is watts)
    :param fatigue: Comma separated list of normal, kj0 or kj1 to return normal and/or fatigued curves
    """
    endpoint = f"/api/v1/activity/{id}/power-curves{ext}"
    params = {}
    json_data = None
    if types is not None:
        params["types"] = types
    if fatigue is not None:
        params["fatigue"] = fatigue
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getPaceHistogram')
def getPaceHistogram(id: str):
    """Get activity pace histogram
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/pace-histogram"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityPaceCurve')
def getActivityPaceCurve(id: str, ext: str, gap: Optional[bool] = None):
    """Get activity pace curve in JSON or CSV (use .csv ext) format
    :param id: 
    :param gap: 
    :param ext: 
    """
    endpoint = f"/api/v1/activity/{id}/pace-curve{ext}"
    params = {}
    json_data = None
    if gap is not None:
        params["gap"] = gap
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityMap')
def getActivityMap(id: str, bounds: Optional[List] = None, boundsOnly: Optional[bool] = None, weather: Optional[bool] = None):
    """Get activity map data
    :param id: 
    :param bounds: Optional comma separated bounding box (left, top, right, bottom) to limit points returned
    :param boundsOnly: Only return the map bounds, not the latlngs
    :param weather: Include weather points if available
    """
    endpoint = f"/api/v1/activity/{id}/map"
    params = {}
    json_data = None
    if bounds is not None:
        params["bounds"] = bounds
    if boundsOnly is not None:
        params["boundsOnly"] = boundsOnly
    if weather is not None:
        params["weather"] = weather
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getIntervalStats')
def getIntervalStats(id: str, start_index: int, end_index: int):
    """Return interval like stats for part of the activity
    :param id: 
    :param start_index: 
    :param end_index: 
    """
    endpoint = f"/api/v1/activity/{id}/interval-stats"
    params = {}
    json_data = None
    if start_index is not None:
        params["start_index"] = start_index
    if end_index is not None:
        params["end_index"] = end_index
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getHRTrainingLoadModel')
def getHRTrainingLoadModel(id: str):
    """Get activity heart rate training load model
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/hr-load-model"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getHRHistogram')
def getHRHistogram(id: str, bucketSize: Optional[int] = None):
    """Get activity heart rate histogram
    :param id: 
    :param bucketSize: Beats per bucket (default 5)
    """
    endpoint = f"/api/v1/activity/{id}/hr-histogram"
    params = {}
    json_data = None
    if bucketSize is not None:
        params["bucketSize"] = bucketSize
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getActivityHRCurve')
def getActivityHRCurve(id: str, ext: str):
    """Get activity heart rate curve in JSON or CSV (use .csv ext) format
    :param id: 
    :param ext: 
    """
    endpoint = f"/api/v1/activity/{id}/hr-curve{ext}"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadActivityGpxFile')
def downloadActivityGpxFile(id: str, power: Optional[bool] = None, hr: Optional[bool] = None):
    """Download Intervals.icu generated activity gpx file
    :param id: 
    :param power: Include power data
    :param hr: Include heart rate data
    """
    endpoint = f"/api/v1/activity/{id}/gpx-file"
    params = {}
    json_data = None
    if power is not None:
        params["power"] = power
    if hr is not None:
        params["hr"] = hr
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='getGapHistogram')
def getGapHistogram(id: str):
    """Get activity gradient adjusted pace histogram
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/gap-histogram"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadActivityFitFile')
def downloadActivityFitFile(id: str, power: Optional[bool] = None, hr: Optional[bool] = None):
    """Download Intervals.icu generated activity fit file
    :param id: 
    :param power: Include power data
    :param hr: Include heart rate data
    """
    endpoint = f"/api/v1/activity/{id}/fit-file"
    params = {}
    json_data = None
    if power is not None:
        params["power"] = power
    if hr is not None:
        params["hr"] = hr
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='downloadActivityFile')
def downloadActivityFile(id: str):
    """Download original activity file, Strava activities not supported
    :param id: 
    """
    endpoint = f"/api/v1/activity/{id}/file"
    params = {}
    json_data = None
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='findBestEfforts')
def findBestEfforts(id: str, stream: str, duration: Optional[int] = None, distance: Optional[float] = None, count: Optional[int] = None, minValue: Optional[float] = None, excludeIntervals: Optional[bool] = None, startIndex: Optional[int] = None, endIndex: Optional[int] = None):
    """Find best efforts in the activity
    :param id: 
    :param stream: Stream to search
    :param duration: Duration of each effort in seconds
    :param distance: Distance of each effort in meters
    :param count: Number of efforts to return
    :param minValue: Minimum average value for each interval, intervals will expand if specified
    :param excludeIntervals: If true portions of the stream that are included in work intervals are not considered
    :param startIndex: First point in stream to consider
    :param endIndex: Last point in stream to consider (exclusive, default is whole stream)
    """
    endpoint = f"/api/v1/activity/{id}/best-efforts"
    params = {}
    json_data = None
    if stream is not None:
        params["stream"] = stream
    if duration is not None:
        params["duration"] = duration
    if distance is not None:
        params["distance"] = distance
    if count is not None:
        params["count"] = count
    if minValue is not None:
        params["minValue"] = minValue
    if excludeIntervals is not None:
        params["excludeIntervals"] = excludeIntervals
    if startIndex is not None:
        params["startIndex"] = startIndex
    if endIndex is not None:
        params["endIndex"] = endIndex
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='listEvents')
def listEvents(format: str, oldest: Optional[str] = None, newest: Optional[str] = None, category: Optional[List] = None, limit: Optional[int] = None, calendar_id: Optional[int] = None, ext: Optional[str] = None, powerRange: Optional[float] = None, hrRange: Optional[float] = None, paceRange: Optional[float] = None, locale: Optional[str] = None, resolve: Optional[bool] = None):
    """List events (planned workouts, notes etc.) on the athlete's calendar, add .csv for CSV output
    :param format: 
    :param oldest: Local date (ISO-8601) for oldest event to return, default is today in the athletes timezone
    :param newest: Local date (ISO-8601) for newest event to return (inclusive), default is oldest plus 6 days
    :param category: Comma separated list of categories to filter for (e.g. WORKOUT,NOTES)
    :param limit: Max number of events to return (default is all events)
    :param calendar_id: 
    :param ext: Convert workouts to this format (zwo, mrc, erg or fit) and add workout_filename and workout_file_base64 to workout object
    :param powerRange: Percentage used to convert fixed power targets into a range for outdoor workouts only (default is 2.5 or whatever is configured in the Garmin box in /settings)
    :param hrRange: Percentage used to convert fixed HR targets into a range (default is 1.5 or whatever is configured in the Garmin box in /settings)
    :param paceRange: Percentage used to convert fixed pace targets into a range (default is 2.5 or whatever is configured in the Garmin box in /settings)
    :param locale: Locale (en, es, de etc.) to use for workouts with steps in multiple languages
    :param resolve: Resolve power, heart rate and pace targets to watts, bpm and m/s respectively
    """
    if not ATHLETE_ID:
        return {"error": "Athlete ID not set. Please call set_credentials first."}
    endpoint = f"/api/v1/athlete/{ATHLETE_ID}/events{format}"
    params = {}
    json_data = None
    if oldest is not None:
        params["oldest"] = oldest
    if newest is not None:
        params["newest"] = newest
    if category is not None:
        params["category"] = category
    if limit is not None:
        params["limit"] = limit
    if calendar_id is not None:
        params["calendar_id"] = calendar_id
    if ext is not None:
        params["ext"] = ext
    if powerRange is not None:
        params["powerRange"] = powerRange
    if hrRange is not None:
        params["hrRange"] = hrRange
    if paceRange is not None:
        params["paceRange"] = paceRange
    if locale is not None:
        params["locale"] = locale
    if resolve is not None:
        params["resolve"] = resolve
    return make_request("GET", endpoint, params=params, json=json_data)

@mcp.tool(name='disconnectApp')
def disconnectApp():
    """Disconnect the athlete from the app matching the bearer token
    """
    endpoint = f"/api/v1/disconnect-app"
    params = {}
    json_data = None
    return make_request("DELETE", endpoint, params=params, json=json_data)


if __name__ == "__main__":
    mcp.run()
