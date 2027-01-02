# Final Project: MachineX — Industrial Intelligence Platform

HSBI Databases final project (WS 2026/27). **MachineX** is an SQLite database, ten official SQL queries and a web application for the maintenance team of **RICE & SHINE**, a fictional manufacturer of agricultural machinery with five plants in Germany (Düsseldorf, Gütersloh, Bielefeld, Cologne, Frankfurt) and 100 production machines.

MachineX loads one year (2015) of hourly sensor readings, errors, failures and maintenance events, detects abnormal conditions, explains which machine a technician should visit first and manages the resulting maintenance work.

![MachineX home page: the factory map of Germany](https://github.com/Emannual20/Databases-Final-Project-Repository/blob/main/docs/images/machinex-factory-map.png)

## Live demonstration

**[buddybikes-hsbi.swedencentral.cloudapp.azure.com/machinex](https://buddybikes-hsbi.swedencentral.cloudapp.azure.com/machinex/)**

Open it in any current browser on a computer, tablet or phone. Visitors have **read-only** access to every dashboard, chart, query form and report. Changing records needs an account given personally by the group; no production account is published in this repository.

## Main features

| Area | What it offers |
| --- | --- |
| Factory map (home page) | Map of Germany with the five plants, their machine counts and status; click a plant to open its floor |
| Machine monitoring | Machine explorer, machine pages, sensor operating ranges and thresholds |
| 2D and 3D factory | Floor plan and interactive 3D view of each plant; click a machine to select it everywhere |
| Sensor analytics | Readings, 24-hour averages and 7-day baselines for voltage, rotation, pressure and vibration |
| Predictive maintenance | Daily 06:00 check-in with inspection and maintenance recommendations (Rayan) |
| Immediate telemetry alerts | Database trigger that opens an alert when a single reading breaks a rule (Aron) |
| Technician Daily check-in | After sign-in, each technician sees only the work assigned to them |
| Work orders and planning | Work orders with Q7 technician coverage and database-checked status changes; maintenance calendar |
| Risk and operations | Machine risk ranking; simulated operations with machine states and OEE |
| Database analytics | ER diagram, integrity checks, query plans and the ten official query forms |
| Official course interface | Datasette (`serve.py`) with every query Q1–Q10 as a form and the work-order pages |

The top filter bar and the left menu hide automatically and reappear when the pointer reaches the screen edge; each has its own pin.
