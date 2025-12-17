# company-emailer
A python script that accesses a CSV full of company email addresses and automatically emails them all with whatever contents you want. Uses Google OAuth for email authentication

# Context
We all know how difficult the job market is right now. Especially for me as a second year college student. I'm ideally not looking to go to university and would rather persue a degree apprenticeship, but with them being scarce and already exhausing most online listings and not hearing anything promising back, I've resorted to other means of finding them like [this](https://github.com/drrusdev/company-emailer).

## Gathering data

The first step I took in making this was asking [Grok](https://grok.com) to create me a CSV list of all the tech companies near me that may potentially be needing/looking for software developer apprentices. It gave me a decent list, however I won't be sharing out of respect for the companies on the list.
I know this isnt the most optimal way to scrape data for this project, especially because I had to manually find some of the emails myself and a lot just werent listed full stop, its the quickest way I can think of doing it currently.
I do have Grok tokens, and may at some point add API integration to make this process fully automated.

## Retirement of basic authentication

When originally starting to create this application, my first prototype used smtplib and basic authentication. I soon came to realise this wouldnt work, as [Microsoft](https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-basic-authentication-exchange-online) and [Google](https://support.google.com/a/answer/14114704?hl=en) (the 2 email providers I tried) have both retired basic authentication and require some variant of OAuth.

In order to account for this, both Microsoft and Google both have python mail libraries that have OAuth support astandard. For my project, I decided to go with Google's as I didn't have access to the Azure dashboard.

## Setup with Gmail

To setup with Gmail you have to:
1. Head to https://cloud.google.com
2. Create a new project - I called mine Gmail
3. Search "api" in the top bar and select API's and services
4. Click enable API's and services, and search for Gmail in the API library
5. Setup your default credentials: You will be accessing user data and need to make the OAuth Client ID "Desktop app". Download the credentials to credentials.json after you have done that.
6. Then go to the Gmail API details, go to "OAuth consent screen", "Audience" and add yourself as a test user

Then you are good to go!

<details>
  <summary>Psst</summary>
  If I have recently contacted your companies regarding apprenteships, theres a chance I used this tool. xD
</details>