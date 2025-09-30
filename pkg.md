**CS 310: Week 5 - Package Update Checker**

Report

1. How did you get the list of packages?
    I ran apt update to refresh the packages list and then apt list --upgradable captures them.

2. What is the crontab sequence to run the script?
    It's 0 0 * * 0 so every Sunday at midnight, so weekly.

3. Since this script would require root, how do you install a crontab for root?
    sudo crontab -e open the root crontab which will let you schedule it with its required permissions.