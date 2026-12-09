from bs4 import BeautifulSoup
import requests
import discord
from discord.ext import commands,tasks
from datetime import datetime, timedelta
import pytz
import asyncio


async def extract_star():
    response = requests.get("https://us.econoday.com/")
    soup = BeautifulSoup(response.text, "html.parser")
    today = soup.find(name="td", class_="events seldate")
    stars = today.find_all(name="div",class_="econoevents star")
    embeds = []
    for star in stars:
        print()
        print()
        anchor = star.find(name="a")
        anchor_link = "https://us.econoday.com/" + anchor.get("href")

        response_link = requests.get(anchor_link).text
        soup_link = BeautifulSoup(response_link,"html.parser")

        print("***[IMP] " + star.getText() + " [IMP]***")

        table = soup_link.find(name="table",class_="actual_consensus_box event_values")
        rows = None
        try:
          rows = table.find_all(name="tr")
        except error:
          print("Couldn't find data")
          

        top_row_elements = rows[0].find_all(name="td")
        top_row_elements.pop(0)
        combined_top_row_elements = ""
        for element in top_row_elements:
            combined_top_row_elements += element.getText() + "   "
        print(combined_top_row_elements)

        rows.pop(0)
        for row in rows:
            row_text = ""
            row_elements = row.find_all(name="td")
            for element in row_elements:
                row_text += element.getText() + "   "
            print("*" + row_text)

        #Embed
        embed = discord.Embed(
            title=star.getText(),
            description="Market Calender",
            color=discord.Color.dark_grey(),
        )

        for row in rows:
            top_row = ["Prior","Prior Revised","Consensus","Consensus Range","Actual" ]
            data = row.find_all(name="td")
            topic = data[0].getText()
            data.pop(0)
            final_value = ""
            i = 0
            for val in data:
                final_value += top_row[i] + ": " + val.getText() + "\n"
                i += 1

            embed.add_field(name="**" + topic + "**",value=final_value,inline=False)
        embeds.append(embed)

    return embeds

async def extract_djstar():
    response = requests.get("https://us.econoday.com/")
    soup = BeautifulSoup(response.text,"html.parser")
    today = soup.find(name="td", class_="events seldate")
    stars = today.find_all(name="div",class_="econoevents djstar")
    embeds = []
    for star in stars:
        print()
        print()
        anchor = star.find(name="a")
        anchor_link = "https://us.econoday.com/" + anchor.get("href")

        response_link = requests.get(anchor_link).text
        soup_link = BeautifulSoup(response_link,"html.parser")        

        print("***[IMP] " + star.getText() + " [IMP]***")

        table = soup_link.find(name="table",class_="actual_consensus_box event_values")

        if table != None:
          rows = table.find_all(name="tr")
  
          top_row_elements = rows[0].find_all(name="td")
          top_row_elements.pop(0)
          combined_top_row_elements = ""
          for element in top_row_elements:
              combined_top_row_elements += element.getText() + "   "
          print(combined_top_row_elements)
  
          rows.pop(0)
          for row in rows:
              row_text = ""
              row_elements = row.find_all(name="td")
              for element in row_elements:
                  row_text += element.getText() + "   "
              print("*" + row_text)
  
          #Embed
          embed = discord.Embed(
              title=star.getText(),
              description="Market Calender",
              color=discord.Color.dark_grey(),
          )
  
          for row in rows:
              top_row = ["Prior","Prior Revised","Consensus","Consensus Range","Actual" ]
              data = row.find_all(name="td")
              topic = data[0].getText()
              data.pop(0)
              final_value = ""
              i = 0
              for val in data:
                  final_value += top_row[i] + ": " + val.getText() + "\n"
                  i += 1
  
              embed.add_field(name="**"+topic+"**",value=final_value,inline=False)
          embeds.append(embed)

    return embeds

async def get_rest():
    response = requests.get("https://us.econoday.com/")
    soup = BeautifulSoup(response.text, "html.parser")
    today = soup.find(name="td", class_="events seldate")
    if today != None:
      primary = today.find_all(name="div", class_="econoevents")
      embed = discord.Embed(title="Secondary News", description="Market Calendar", color=discord.Color.dark_grey())
      
      for a in primary:
          link = a.find(name="a")  # Find the <a> tag
          date = a.find(name="span", class_="evnt_dt")  # Find the date <span>
          
          if link is not None:  # Check if the <a> tag was found
              link_text = link.get_text()  # Get text from the <a> tag
              if date is not None:  # Check if the date <span> was found
                  print(link_text + " " + date.get_text())
                  embed.add_field(name="**" + link_text + "**", value=date.get_text(), inline=False)
              else:
                  print(link_text)
                  embed.add_field(name="**" + link_text + "**", value="Not Found", inline=False)
          else:
              embed.add_field(name="Data Not found", value="Data not found")
      return embed
    else:
        embed.add_field(name="Data Not found", value="Data not found")
        return embed
intents = discord.Intents.default()

intents.messages = True

bot = commands.Bot(command_prefix="/",intents=intents)

@bot.event
async def on_ready():
    print("Bot has logged in!")
    channel = bot.get_channel(1194117752500265010)
    await channel.send("Hello World!")
    await send_message_at_5am.start()

ET = pytz.timezone('US/Eastern')
CHANNEL_ID = 1194117752500265010
@tasks.loop(hours=24)
async def send_message_at_5am():
    now = datetime.now(ET)
    target_time = now.replace(hour=5, minute=0, second=0, microsecond=0)

    if now > target_time:
        # If the current time is already past 5 AM, set the target to the next day
        target_time += timedelta(days=1)

    # Calculate the time to wait until 5 AM
    wait_time = (target_time - now).total_seconds()
    await asyncio.sleep(wait_time)

    channel = bot.get_channel(CHANNEL_ID)
    response = requests.get("https://us.econoday.com/")
    soup = BeautifulSoup(response.text, "html.parser")
    today = soup.find(name="td", class_="events seldate")
    rest_embeds = await get_rest()
    if today != None:
        embeds = await extract_star()
        dj_embeds = await extract_djstar()
        
        for embed in embeds:
            await channel.send(embed=embed)
        for embed in dj_embeds:
            await channel.send(embed=embed)
    else:
        embed = discord.Embed(title="Today's data not found!")
        await channel.send(embed=embed)
    await channel.send(embed=rest_embeds)


@bot.command()
async def calendar(ctx):
    # Create an embed
    response = requests.get("https://us.econoday.com/")
    soup = BeautifulSoup(response.text, "html.parser")
    today = soup.find(name="td", class_="events seldate")
    rest_embeds = await get_rest()
    if today != None:
        embeds = await extract_star()
        dj_embeds= await extract_djstar()
        
        for embed in embeds:
            await ctx.send(embed=embed)
        for embed in dj_embeds:
            await ctx.send(embed=embed)
    else:
        embed = discord.Embed(title="Today's data not found!")
        await ctx.send(embed=embed)
        # Send the embed to the channel
    await ctx.send(embed = rest_embeds)

@send_message_at_5am.before_loop
async def before_send_message_at_5am():
    await bot.wait_until_ready()

bot.run("MTI3NDAxMjg1MTQzNDE2NDMzMA.GUrFtt.BNb1z04Y2e23xpKQ17D0RReyWDVrXQtzhXAoO8")