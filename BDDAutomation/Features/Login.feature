Feature: Verifying the launching and login into the application

@sanity
Scenario: Verifying login with valid data

Given when user in launch page with login page is displayed
When user enters in user name in user name field
And user enters the password in the password field
And user clicks on the submit button and logged in successfully


@sanity @smoke
Scenario: Verifying user unable to login with invalid credentials

Given when user in launch page with login page is displayed
When user enters invalid user name in user name field
And user enters the invalid password in the password field
And user clicks on the submit button and user notlogged in not successfully error message displayed

@smoke
Scenario: Verifying user unable to login with empty fields data

Given when user in launch page with login page is displayed
When user not enters in user name in user name field
And user not enters the password in the password field
And user clicks on the submit button and user not logged in successfully error message displayed
