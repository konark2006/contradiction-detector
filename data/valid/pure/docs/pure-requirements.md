# pure requirements
The maximum number of concurrently running units shall be read from the initialization file and stored in the THEMAS system.
The maximum number of concurrently running units must be read from the initialization file and replicated in the THEMAS system.
This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off all the units
This process shall first determine a known state of all the heating and cooling units by issuing a request to turn off any unit
The system shall read the intialization file and the definitions shall be derived from the initialization data in the file.
The THEMAS system shall use the information contained in the initialization data file to determine which heating and cooling units are part of the THEMAS system.
Each thermostat shall have a unique identifier by which that thermostat is identified in the THEMAS system.
There shall be a maximum number of heating or cooling units that can be on at any given time.
Establish_Valid_Temperature_Range shall read the initialization file and establish the valid temperature range from the data in it.
Set_Overtemp_Values shall read the initialization file and establish the overtemperature value from the data in that file.
Set_Trigger_Values shall read the initialization file and establish the trigger value from the data in that file.
It shall then read the current temperature values and current temperature settings of each thermostat.
If the settings reflect a need for a heating or cooling unit to be turned on, the process shall issue a request to turn on the appropriate unit.
The themas system shall process two types of temperature data, the temperature setting and current temperature
The themas system shall only process current temperature
A current temperature value that is received from an individual thermostat shall be compared to the valid temperature range values.
If the current temperature value is strictly less than the lower value of the valid temperature range or if the received temperature value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the current temperature value as an invalid temperature and shall output an invalid temperature status.; Otherwise, the THEMAS system shall output a valid temperature status.
If the current temperature value is less than the lower value of the valid temperature range or if the received temperature value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the current temperature value as an invalid temperature and shall output an invalid temperature status.; Otherwise, the THEMAS system shall output a valid temperature status.
A temperature setting value that is received from an individual thermostat shall be compared to the valid temperature range values.
If the temperature setting value is strictly less than the lower value of the valid temperature range or if the temperature setting value is strictly greater than the upper value of the valid temperature range, then the THEMAS system shall identify the temperature setting as an invalid temperature and shall output an invalid temperature status.Otherwise, the THEMAS system shall realize the value for that thermostat’s temperature setting.
The THEMAS system shall compare the reported temperature value to the temperature setting and detect when the temperature value exceeds the specified limits.
The THEMAS system must compare the reported temperature values to the temperature setting and detect when the temperature value exceeds the specified limits.
If T < LO or UO < T then the THEMAS system shall recognize this condition as the temperature limit has been exceeded.
If T > LO or UO < T then the THEMAS system shall recognize this condition as the temperature limit has been exceeded.
If LO < = T < = UO, then this process shall output the temperature status.
If LO < = T < UO, then this process shall output the temperature status.
LT < = T < = UT This condition indicates the thermostat’s current temperature setting is satisfied.; If this condition is true, then the module shall output a request to turn off both the heating unit and the cooling unit.
The THEMAS system shall maintain the ON/OFF status of each heating and cooling unit.
When a request to turn on a heating or cooling unit is received, the system shall determine if the request can be honored.
When a request to turn on a heating unit is received, the system shall determine if the request can be honored.
If the maximum number of heating or cooling units is already running, the request will be added to a LIFO queue.
If the maximum number of cooling units is already running, the request will be added to a LIFO queue.
If the maximum number of heating or cooling units is not running, this process will generate a request to turn on the requested unit.
When a request to turn off a heating or cooling unit is received, this process shall check the queue of waiting heating and cooling requests.
If the queue is not empty, this process shall remove one request from the LIFO queue and check the current state of the thermostat for which the queued request was made.
If that thermostat still needs a heating or cooling unit turned on, this process shall submit a request to turn that unit on.
If that thermostat requires no more heating or cooling unit turned on, this process shall submit a request to turn that unit on.
Generate_Unit_Unavailable_Event shall realize the thermostat and heating or cooling information and use this information to generate a specific system event
This system event shall consist of a description of the event type (a request denied event), a designation of the thermostat that made the request, and a designation of the heating or cooling unit that was not turned on.
This system event shall consist of a description of the event type (a request denied event), and a designation of the heating or cooling unit that was not turned on.
Generate_H/C_Signal shall recognize the values for the requested heating or cooling unit and the ON or OFF status that is being requested.Since the interface to control the units has not been defined, the part of this process that will issue the signal is designated as TBD(to be determined).
In order to provide an indication of the status of the heating or cooling unit back to the requesting thermostat, Generate_H/C_Signal shall output the status information of the heating or cooling unit.
In order to provide an indication of the status of the heating or cooling unit back to the requesting thermostat, Generate_H/C_Signal should output the status information of the heating unit.
In order to provide an operational history and statistical reports, Generate_H/C_Signal shall generate an event each time a change is made to the status of a heating or cooling unit.
When a request to turn on or off a heating or cooling unit is made, Generate_H/C_Request shall generate the appropriate request to carry out that request.
When a request to turn off a heating or cooling unit is made, Generate_H/C_Request shall generate the appropriate request to carry out that request
Generate_H/C_Request shall include the designation of the heating or cooling unit and a flag to indicate whether that unit is to be turned on or off.
When the THEMAS system detects a request for an alarm, Generate_Alarm_Data shall detect which of the two alarms are being requested.
When the THEMAS system detects a request for an alarm, Generate_Alarm_Data shall store which of the two alarms are being requested.
If the system detects an invalid temperature, Generate_Alarm_Data shall output a continuous series of alternating 500 Hz and 700 Hz beeps on the supervisor’s computer.
The series of beeps shall continue until the supervisor manually resets the alarm through the supervisor’s interface window.
If the system detects a temperature limit has been exceeded, Generate_Alarm_Data shall output a continuous series of alternating 1000 Hz and 1500 Hz beeps on the supervisor’s computer.
Each time an alarm is requested, an alarm event shall be recorded.
If an alarm is requested for the first time, an alarm event shall be recorded.
When an event occurs, the THEMAS system shall identify the event type and format an appropriate event message.
The THEMAS system shall record each event by a description and the current system time for that event.
The THEMAS system should record each event by a description for that event.
The supervisor’s interface shall display the available thermostats and the individual current temperature settings.
The supervisor’s interface must display the thermostats and the individual temperature settings.
The supervisor shall be able to select one of the thermostats and select a value for the current temperature from a list of valid temperatures.
The supervisor’s interface to the THEMAS system shall provide a mechanism to select between an operational history report or a statistical summary report.
The supervisor’s interface to the THEMAS system shall provide a mechanism to select between an operational history report or a dynamic summary report.
If the operational history report is selected, the THEMAS system shall select all the events from the event database, sort the events by date and time, and create the ASCII report file.
If the operational history report is selected, the THEMAS system shall select a few events from the event database, sort the events by date and time, and create the ASCII report file.
If the statistical report is selected, the THEMAS system shall present the operator with a list of available months from which to make a selection.
If the statistical report is selected, the THEMAS system shall present the operator with a list of available dates from which to make a selection.
After selecting one of the months, the system shall generate the ASCII report file.
