---
title: "Building the tool that makes YOUR app RANK"
channel: Arthur Spalanzani
date: 2026-03-30
url: "https://www.youtube.com/watch?v=VIjWSaddAAg"
cover: imgs/cover.jpg
description: "Get more downloads + track Apple Ads ROAS: https://appsprint.app/mac"
language: en
---

# Building the tool that makes YOUR app RANK

Get more downloads + track Apple Ads ROAS: https://appsprint.app/mac

## Table of Contents

* [00:00:00] ASO tool update
* [00:00:44] ASO tool introduction
* [00:02:00] Self-hosting infrastructure
* [00:03:49] App deployment
* [00:05:05] Website SEO improvements
* [00:06:17] API monitoring
* [00:07:32] Customer support patch
* [00:08:43] Feature implementation
* [00:09:51] Competitor analysis
* [00:11:42] Map visualization feature
* [00:14:51] Similar app discovery
* [00:16:14] Community feedback
* [00:17:16] Future development


![cover](imgs/cover.jpg)

## [00:00:00] ASO tool update

In my last video, I talked about ASO and how I used it to generate my first revenue on my different apps. But I also talked about the tool that I built, a Mac app, to help you guys build your own ASO. And honestly, I didn't expect what happened next. I got more than 120 trials on the tool, which is really good traction, like actual developers actually using it and actually breaking it. And even Expo reposted my video on X, which was insane. But the 120 trials also mean lots of usage and actually enough to hit versus limits. So I want to dedicate the next two days to improve the app also ship new features because I got lots of feature request selfost the back end the front end also improve my landing page and make actually everything better. So let's start building. It's me from the future. I was [00:00:00 → 00:00:46]

## [00:00:44] ASO tool introduction

editing the video and I completely forgot to explain what was apprent. So in 20 seconds, AppSraints ASO is just an ASO tool, app store optimization tool that will help you find the right keywords to boost your rankings and then get more downloads on the app store. So obviously you can search and find keywords. You can also check your competitors to see your competitor's downloads, revenue, screenshots, but also niche analysis to have an idea of the revenue share and download share. [00:00:46 → 00:01:11]

And finally, the world rankings. The most important feature, the keyword rankings for your specific competitor if you want to steal their keywords. The explore page to explore the whole app store. And finally, three tools. The app store page to edit your different locals directly in appsprints. Price localization to localize your different subscription prices to follow purchasing power indexes and to get more revenue all around the world. And finally, Apple ads. If you want to create and manage your campaigns, you can do it directly in the app. So again, it's me from the future, but in this video, I'm going to build the competitors tab with all of that data. I'm currently at 122 trials. [00:01:11 → 00:01:47]

I posted my video the 19th, so four days ago, and right now the conversion rate is 50% because I had two trials there. I don't really know where this traffic came from, but still that's two trials for free. My architecture is so simple. [00:01:47 → 00:02:02]

## [00:02:00] Self-hosting infrastructure

I'm using a railway to host my database and my API. And for the front end, I'm using Versail. The only problem is that Versel limits your number of edge requests at 1 million per month. I think that I did super quickly. even though it was quite optimized. So I'm going to self-host everything like my front end and back end on Coolify. Kify is just a versel alternative where you put Kify on your server, you link it to your GitHub and it works exactly like Versel. Once you push to GitHub, it will autodeploy. [00:02:02 → 00:02:35]

So that's freaking cool. And because I will sell first my website like my landing page, I want to also sell first the database and the API. And to do that I thought about using Orac cloud. So I will create the server on Ora if everything works and self first everything my front end and my back end. [00:02:35 → 00:02:55]

And let's see how it goes. The instance is created. Actually it was very simple. The hardest part was signing up to Iraq because they don't want you to use virtual credit cards and I only have virtual credit cards for my business. So I had to use my personal physical card to sign up otherwise it wouldn't work. I don't really know why. I have 12 GB of RAM and two CPU cores and I put 100 GB of disk memory. Now I will just install a Koolifi. I already did it once and it's super easy and very fast. You just click on selfate and that's it. You just have to run that. I also bought a domain name like 5 hours ago because I was using my business a domain name. My business is called tap and swipe but the tool is called appsprint. So it made no sense to host on my tap and swipe [00:02:55 → 00:03:44]

website. So I bought appsprint.app and I will host my landing page there. [00:03:44 → 00:03:49]

## [00:03:49] App deployment

This is the Koolifi dashboard. It's quite complicated but super smart. I mean it's so cool that you're able to do everything that Versel does but for free. I mean why not? Everything should be set up. Cloud code helped me a lot because you can actually generate API keys. you give them to clude and cloud will access your coolify instance and set up things for you whatever it is and now I linked it uh to my small cloud flare and look at that on appsprint.app app. You now have access to my landing page which is perfect. Now we will try to self host the API. I have a database some proxies to make some requests to Apple servers. And now let's self the API. The ISO API is also deployed. It was very fast. I just had to link it uh [00:03:49 → 00:04:36]

to GitHub and it auto deployed. Kifi is a freaking good tool. It's like so easy to use. Um so this is the macap and the macap is now calling my back end uh when I want to make a request for instance when I want to have uh the popularity and difficulty score for baby in Norway I'm calling my back end which was before that on railway but um now the DNS is to my coolify API and it still works so let's go all the back end part is done I'm just going to work quickly on my [00:04:36 → 00:05:08]

## [00:05:05] Website SEO improvements

website I want to add a blog because I want to have better SEO O SEO is just a way to improve organic traffic to the website through Google searches. For instance, when people will look for, oh, let's find the best way to find good keywords uh for Apple, it will link to my blog, my my blog on my website to drive even more traffic because if people find cool informations on my blog, they might then uh go to the website and just purchase a a mic license to help them do the ASO. So, let's do that. Image is also really important, not only text content. That's why I'm drafting a few images in Canva to add them to my blog post. My blog posts are done. I just made three articles about questions that I think are relevant to my niche to hopefully drive more traffic. We will see. It's just an experiment. I've never done that before, but I've read a few times online [00:05:08 → 00:06:00]

that it was really important to have a blog to drive more traffic. And I did also the setup in Google Search Console. So, right now I have nothing because I just did it. But I will keep you posted on Twitter um about how it goes. It's an experiment. I hope I can get more traffic. But we will see. One thing that was super hard to track was just how the API is going because I don't have any [00:06:00 → 00:06:23]

## [00:06:17] API monitoring

analytics. I have sentry in the Mac app to know if there is any crash, but I don't know how people are using it. So, Cloud Code, my best friend, just created me a dashboard where I can see in the last 24 hours how many requests I got on the API and how the API is working. Is it broken? Do I need to change stuff or just to get an overall idea of how it's going and how it's used? And as you can see, in the last uh 24 hours, we got nearly 15,000 requests to the API. It's just huge. I'm so happy because I'm deep in the building phase. I have lots of feedbacks and I have to improve the product and I love building. Now it's time to implement a few feature requests. I don't think that I will have lots of time today but tomorrow I have a really really smart idea I think at [00:06:23 → 00:07:10]

least that I want to implement. A few users asked for it but today I will just implement small stuff like more filters. I got a lot uh that request also a way to personalize how this looks. Let's say I don't want to have the target column and I don't want to have the the MR column. So how can I personalize how the app look? So let's add a few features. [00:07:10 → 00:07:32]

## [00:07:32] Customer support patch

Live problem. 14 minutes ago I received an email from one of my customer. I'm using recent to send emails and I said at the end of the email, oh if you have any question just answer to that email. But I didn't link uh this email to my own mailbox. So I I can't receive anything. So, he's like, "Hey, I emailed you a few times, but you did not answer, obviously, because I made an error in my backend code." He actually sent the nicest email with, "The app works amazing. Keep up the work." I can't explain how it feels, but it feels so good to have that kind of feedback when you're building a product. And actually, the problem was that he upgraded from the solo to pro version, but it didn't reflect uh that in the app. He was stuck with only one app. So that was a small backend problem that I already patched. [00:07:32 → 00:08:19]

But as you can see, nothing ever goes according to plan. Now it should be fixed and I answer them as fast as possible. And I think it's really important to have very good customer support. Once anyone has a problem, you need to answer and fix it as fast as possible. Otherwise, you will lose your clients. But this is my first pro client that converts from the free trial. So it's so cool. Now, let's go back to the [00:08:19 → 00:08:43]

## [00:08:43] Feature implementation

feature implementation. That took way more time than expected, but now it works. You can filter by anything, by target, uh, by download number, by liked only. Uh, I also added the possibility to like some keywords if you want to keep them at the top so they will be shown as liked because lots of people were like, okay, this is very cool, but I want to keep some keywords at the top because I know those are the best ones. [00:08:43 → 00:09:11]

And the last thing is that you can now remove some columns. If you want to keep uh just a few like the most important ones for you, you can do it. And now it's much cleaner uh because I think uh I added lots of informations and some people were a bit lost. So that way you can personalize how your dashboard looks and I think it's so nice. The the thing that was quite hard to do was the resizing when you add or remove a column to keep good uh width for the columns to avoid uh very small ones or very big ones to keep the layout quite clean. And it was way harder than expected, but now [00:09:11 → 00:09:51]

## [00:09:51] Competitor analysis

it works. Hey there, let's start our second day of building. I'm really happy today because one of my community members shared this morning that he reached €50 per day on his app. It was super hard. We worked a lot. I mean, he worked a lot on his ASO during the group calls. And he also made a lot of iterations on his on boarding and payroll because he has an AI app with credits. So, it was quite hard. It's a different business model than regular apps. I would say I will put a screenshot somewhere to to show you. But that feels really good because the strategy is working not only for me but for other people. You just need to work and iterate a lot. It's a very long process. It took nearly two months. But now it's only the beginning. I know uh this guy is hungry and he will scale even more. But now let's talk about the [00:09:51 → 00:10:37]

building part because we have some stuff to do. I want to implement a gamecher feature. I want in the app to be able to show you a competitor's information or any app, not only your competitors. I want you to see uh the estimated monthly downloads, but also the revenue, the screenshots, the app icon, the title, subtitle, like general data. And if I have enough time, I also want to show you for all the different apps on what keywords they are currently ranking. [00:10:37 → 00:11:07]

That way, you will be able to see your competitor's keywords. And I think it's just a game changer feature because right now, as I probably told you, uh on Astro, there is a similar feature that is not working very well. Um it will give you pretty much every time very generic keywords not specifically targeted to to your specific competitor. [00:11:07 → 00:11:27]

So I want to implement that. Uh but first let's start by simply building the root. So with general informations then maybe global rankings if I'm able to do so and then the keywords part. [00:11:27 → 00:11:42]

## [00:11:42] Map visualization feature

Okay. So let me run it right now. It looks like that I've made uh a way to pin your different competitors. So you can pin them on your tab. You can also look for different competitors. Let's say I want to look for Babul, the language learning app. And you have the list of the different apps. You click on it. It will load the app details. So I'm loading the screenshots, the average ratings, the number of rating, the estimated monthly download, the estimated revenue, the jaw, the bundle ID, release, and last update. I think those are like very basic informations. I already had them on my API. So it was very fast to implement. [00:11:42 → 00:12:22]

That's the base. Now I want to show you the ratings depending on the different countries. This is super valuable. You will be able to see okay this app is working super well in Europe but not uh in Asia. And based on that you can maybe guess about uh their marketing strategy or just the way they are spending money on ads. So I think that's really important to add. So I'm going to try to add some kind of map to show you uh where the app is ranking. It's me. I'm back like literally 15 minutes later, actually I completely overthought the complete process because I already know the current rankings of different apps all around the world. So when you look for a specific app, I just have to look, oh, is this app ranking in any country? [00:12:22 → 00:13:06]

If yes, add it back in the in the response. So it was just a basic SQL query. And now if we check an app, as you can see, there is a map. I just show the rankings if I know them in the different countries. So for Dualingo, it looks quite sick because they are ranking everywhere like in 73 countries. [00:13:06 → 00:13:27]

The hardest part I thought would be in the back end, but not at all. Actually, it was simple. The hardest part was literally rendering the map because I'm using Gio Gzone, which is just a GSON file that I'm using to render the different countries with the different shapes and then I fill the shape or not depending on the rankings in that country. But actually it's quite hard to do that fast because there is lots of data to render all the different borders and it takes some time. So I had to find a very smart way. Actually code found a smart way and now it's working and fast because at the beginning when you clicked on an app it would literally take 5 seconds to load. And as you can see the opacity is different depending on uh which top the app is ranking like is it in top 10, top 50, top 100 or top 200 and if you over the country you know [00:13:27 → 00:14:20]

the exact ranking. So for instance with this app which is Babble as you can see it's ranking super well in Germany also in Cameroon quite well in the US and in Canada. So you can say okay maybe if it's working well the keywords they are using in Germany are quite good or maybe they are doing some ads there and it works well. So you can gather super super smart data uh by just looking at that map and I don't know what you think but it also looks super cool. So now let [00:14:20 → 00:14:52]

## [00:14:51] Similar app discovery

me try to implement the similar apps. I think I'm going to use a very simple way. Uh if similar apps with same keywords, like if an app is ranking on similar keywords, I would assume that they are similar and I will just take the most similar in the list, maybe the top 50, and we will see how it looks. But I think that's going to work. It's also just adding SQL query to to the answer. Let's see. But that's going to be pretty cool. So that should be good. [00:14:52 → 00:15:21]

Let's consider it still beta feature because it's not perfect. It works as you can see similar apps. You have Babel, Learn Language, Rosetta Stone, language learning, language learning. But if you scroll a lot, oh, learn English, it could work. Can Academy Chad GPT so it begins to be less relevant. [00:15:21 → 00:15:42]

The top is like perfect. So that works. I'm really happy with that feature. I don't want to build too many things before having some feedbacks because if I build like maybe 10 features in this new competitor's app maybe people will say oh uh this part is not as expected I want it that way or that way. So I don't like to build too much without feedbacks. That's why the community is so good because when I make very small updates I just send the the app in the community and people will tell me oh we like that we hate that. Actually let me just show you how it looks. I made a specific channel just to talk about the [00:15:42 → 00:16:19]

## [00:16:14] Community feedback

app and like as you can see I have lots of feedbacks and this one was a very very good feedback because when you install the Mac app some people don't know that you have to drag uh the app inside the application folder and if you don't do that updates can't work so that's exactly what I built once you launch apprento for the first time you will have this model where you have to drag the app and put it in applications and that's why having feedback in whatever you're building right now if it's a mobile app if it's a Mac app if it's a website if it's a SAS whatever you need to have feedbacks because you don't know everything and that's a fact you're not your users you're not paying for your product so you need to have some feedbacks and this one was actually very basic like a lot of Mac apps are [00:16:19 → 00:17:07]

using installers but I completely forgot to implement it and that's why I'm very lucky to have the community with people willing to give me feedbacks anyway Anyways, now let's get back to the app. [00:17:07 → 00:17:17]

## [00:17:16] Future development

The API should be done. And now, perfect. Exactly. Uh, this is the first time that I'm building the app, so I was not sure it would render that well. So, now you can pick whatever app you want. Let's say uh daily affirmations, the I am app. And it should rank on affirmations, daily affirmation, positive affirmations. That's so cool. [00:17:17 → 00:17:39]

I'm in love. I I thought about the feature, but I like did not think it would be that cool. Wow, that's really cool. And the problem that I talked about before was actually a real problem because very big apps exactly like I am are ranking on thousands of keywords and before that I tried the SQL query on all of their ranking keywords and it takes around 2.5 seconds to run on the database which is way too slow. So, I'm only using the top 200 keywords of any app to get that data, like the best 100 keywords. So, that's it. I sent the update for all of my users a few minutes ago. It's now deployed. We will see uh what they think about it. So, that was my two days of building this apprentice [00:17:39 → 00:18:27]

Mac app. I spent a lot of time on the building part and a bit less in the filming part like setting setting up the camera and things like that. I hope it still looks good for you and you enjoyed it. And by the way, I'm trying a new format, not talking only about apps, but about things related to apps. So, if you liked it, just drop a comment telling me what you liked because I won't stop there. I want to build that product and have even more users. Right now, I'm at 156 trials. That's a lot. So, trust me, I will keep building. I hope my next video won't be I got hacked and I got a $20,000 bill for AI credits or I don't know. Um yeah, just keeping updates about what I'm building, whether it's apps or this Mac app. I think it could be very interesting and I could share [00:18:27 → 00:19:14]

stuff that could help you. For instance, SEO things that I learned or pricing strategies or things like that. If you're also building your own app and getting rejected by Apple or trying to find your first users or just trying to learn the marketing part, check out the community. I will put a link in the description. It's the best place to connect with other builders who are doing group calls and sharing knowledge. [00:19:14 → 00:19:37]

Also, I will put a link to the ISO tool in the description as well. And now, stop watching YouTube and go build something. And see you in the next one. Bye-bye. [00:19:37 → 00:19:47]

