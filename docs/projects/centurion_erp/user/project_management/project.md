---
title: Project
description: Projects Documentation for Centurion ERP by No Fuss Computing
date: 2024-06-17
template: project.html
about: https://github.com/nofusscomputing/centurion_erp
---

Projects enable the grouping and management of tasks within a single location/item.


## Features

- [Project Tasks](./project_task.md)


## Details

The fields that show on this tab are the details of a project. Available fields are:

- Status Section

    - `State`, _Optional_ - [State](./project_state.md) of the project

    - `Duration Project`, _Read-Only_ - This field automagically calculates the time spent on the project. This is derived from the time spent on tickets assigned to the project.

    - `Duration Children`, _Read-Only_ - This field automagically calculates the time spent on the project and all sub-projects. This is derived from the time spent on tickets assigned to the project and its children.

    - `Completed`, _Read-Only_ - This field automagically calculates the percentage of the project tasks completed.

    - `Priority`, _Optional_ - Priority of the project.

    - `Estimation Project`, _Read-Only_ - This field automagically calculates the time estimation for the project. This is derived from the time estimation on tickets assigned to to the project.

    - `Estimation Children`, _Read-Only_ - This field automagically calculates the time estimation for the project and sub-projects. This is derived from the time estimation on tickets assigned to to the project and sub-projects.

- Details Section

    - `Project Code`, _Optional_ - Reference code for the project.

    - `Parent Project`, _Optional_ - The parent project that this project belongs to.

    - `Name`, _Required_ - The name for the prorject.

    - `Type`, _Optional_ - [Project Type](./project_type.md).

    - `Planned Start Date`, _Optional_ - When the project is scheduled to start.

    - `Planned Finish Date`, _Optional_ - when the project is scheduled to finish.

    - `Real Start Date`, _Optional_ - When the project actually started.

    - `Real Finish Date`, _Optional_ - When the project actually finished.

- Unnamed Section

    - `Manager User`, _Optional_ - Who is the assigned project manager user.

    - `Manager Team`, _Optional_ - which team is aassigned as the project manager.

- Unnamed Section

    - `Description`, _Optional_ - Description of the project. [Markdown](../core/markdown.md) is supported.


## Tasks

A Project can have tasks added to it. Be it a [project task](./project_task.md) or any other [ticket](../core/tickets.md) type available. To assign a ticket to a project, when editing the ticket select the desired project.


## Milestones

Projects can have milestones created. These milestones can then be assigned to any [ticket](../core/tickets.md). type
