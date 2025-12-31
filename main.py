import discord
from discord.ext import commands
from discord import app_commands

# ======================
# CONFIG (add your id and log channel details with guild id)
# ======================
OWNER_ID =  

LOG_GUILD_ID =    
LOG_CHANNEL_ID =   
# ======================
# INTENTS
# ======================
intents = discord.Intents.default()
intents.members = True

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synced")

bot = MyBot()

# ======================
# EVENTS
# ======================
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_guild_join(guild: discord.Guild):
    invite_link = "❌ Could not create invite"

    try:
        for channel in guild.text_channels:
            if channel.permissions_for(guild.me).create_instant_invite:
                invite = await channel.create_invite(
                    max_age=0,
                    max_uses=0,
                    unique=True,
                    reason="Bot join logging"
                )
                invite_link = invite.url
                break
    except:
        pass

    log_guild = bot.get_guild(LOG_GUILD_ID)
    if not log_guild:
        return

    log_channel = log_guild.get_channel(LOG_CHANNEL_ID)
    if not log_channel:
        return

    humans = len([m for m in guild.members if not m.bot])
    bots_count = len([m for m in guild.members if m.bot])

    embed = discord.Embed(title="🚨 Bot Added to Server", color=0xe74c3c)
    embed.add_field(name="Server Name", value=guild.name, inline=False)
    embed.add_field(name="Server ID", value=guild.id, inline=False)
    embed.add_field(name="Owner", value=f"{guild.owner} ({guild.owner_id})", inline=False)
    embed.add_field(name="Members", value=f"👤 {humans} | 🤖 {bots_count}", inline=False)
    embed.add_field(name="Verification Level", value=str(guild.verification_level), inline=False)
    embed.add_field(name="Invite", value=invite_link, inline=False)

    await log_channel.send(embed=embed)

# ======================
# PERMISSION CHECK
# ======================
def admin_only(interaction: discord.Interaction) -> bool:
    return interaction.user.guild_permissions.administrator

# ======================
# COMMANDS
# ======================

# ---- EVENT DM (ADMIN ONLY + 24H COOLDOWN)
@bot.tree.command(name="eventdm", description="DM everyone in the server (text only)")
@app_commands.checks.cooldown(1, 86400)  # 24 hours
@app_commands.check(admin_only)
async def eventdm(interaction: discord.Interaction, message: str):
    await interaction.response.send_message("📨 Sending DMs…", ephemeral=True)

    sent = 0
    failed = 0

    for member in interaction.guild.members:
        if member.bot:
            continue
        try:
            await member.send(message)
            sent += 1
        except:
            failed += 1

    await interaction.followup.send(
        f"✅ Done\n📤 Sent: {sent}\n❌ Failed: {failed}",
        ephemeral=True
    )

@eventdm.error
async def eventdm_error(interaction: discord.Interaction, error):
    if isinstance(error, app_commands.CommandOnCooldown):
        hours = int(error.retry_after // 3600)
        minutes = int((error.retry_after % 3600) // 60)
        await interaction.response.send_message(
            f"⏳ EventDM is on cooldown.\nTry again in **{hours}h {minutes}m**.",
            ephemeral=True
        )

# ---- DM ONE MEMBER
@bot.tree.command(name="dm_member", description="DM one member")
@app_commands.check(admin_only)
async def dm_member(interaction: discord.Interaction, member: discord.Member, message: str):
    try:
        await member.send(message)
        status = "✅ Sent"
    except:
        status = "❌ Failed (DMs closed)"

    embed = discord.Embed(title="DM Report", color=0x2ecc71)
    embed.add_field(name="Member", value=member.mention, inline=False)
    embed.add_field(name="Message", value=message, inline=False)
    embed.add_field(name="Status", value=status, inline=False)

    await interaction.response.send_message(embed=embed, ephemeral=True)

# ---- DM MULTIPLE MEMBERS
@bot.tree.command(name="dm_multiple", description="DM selected members")
@app_commands.check(admin_only)
async def dm_multiple(
    interaction: discord.Interaction,
    member1: discord.Member,
    member2: discord.Member | None,
    member3: discord.Member | None,
    member4: discord.Member | None,
    member5: discord.Member | None,
    message: str
):
    members = [member1, member2, member3, member4, member5]
    members = [m for m in members if m and not m.bot]

    sent = []
    failed = []

    for member in members:
        try:
            await member.send(message)
            sent.append(member.mention)
        except:
            failed.append(member.mention)

    embed = discord.Embed(title="DM Report (Multiple Members)", color=0x3498db)
    embed.add_field(name="Message", value=message, inline=False)
    embed.add_field(name=f"✅ Sent ({len(sent)})", value=", ".join(sent) if sent else "None", inline=False)
    embed.add_field(name=f"❌ Failed ({len(failed)})", value=", ".join(failed) if failed else "None", inline=False)

    await interaction.response.send_message(embed=embed, ephemeral=True)

# ---- LEAVE SERVER (OWNER ONLY)
@bot.tree.command(name="leave", description="Force the bot to leave a server (OWNER ONLY)")
async def leave(interaction: discord.Interaction, server_id: str):
    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message("❌ You are not allowed.", ephemeral=True)
        return

    guild = bot.get_guild(int(server_id))
    if not guild:
        await interaction.response.send_message("❌ Bot is not in that server.", ephemeral=True)
        return

    await guild.leave()
    await interaction.response.send_message(
        f"✅ Left server **{guild.name}** ({guild.id})",
        ephemeral=True
    )

# ======================
# RUN
# ======================
bot.run("your_bot_thoken_here") #add your bot token here
