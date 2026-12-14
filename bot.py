import os
import discord
from discord import app_commands

TOKEN = os.environ["TOKEN"]

intents = discord.Intents.default()
intents.members = True
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


class Confirm(discord.ui.View):
    def __init__(self, user_id):
        super().__init__(timeout=30)
        self.user_id = user_id

    @discord.ui.button(label="Ja, alles löschen", style=discord.ButtonStyle.danger)
    async def yes(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            return await interaction.response.send_message("Nicht für dich.", ephemeral=True)

        guild = interaction.guild
        await interaction.response.edit_message(content="Lösche alles...hehe", view=None)

        for ch in list(guild.channels):
            try:
                await ch.delete(reason="/clear <BETA>")
            except discord.HTTPException:
                pass

        for role in list(guild.roles):
            if role.is_default() or role >= guild.me.top_role:
                continue
            try:
                await role.delete(reason="/clear")
            except discord.HTTPException:
                pass

@bot.tree.command(name="clear", description="Löscht alle Kanäle und erstellt einen neuen")
@discord.app_commands.checks.has_permissions(administrator=True)
async def clear(interaction: discord.Interaction):
    await interaction.response.defer(ephemeral=True)  # <-- zuerst, sonst Timeout

    guild = interaction.guild
             
        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        
        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")

        kategorie = await guild.create_category("Botizo is Here")
        neu = await guild.create_text_channel("Botizo.de", category=kategorie)
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")
        await neu.send("Der Server wurde geleert @everyone :)")





        try:
            with open("icon.png", "rb") as f:
                icon_bytes = f.read()
            await guild.edit(name="Botizo.de", icon=icon_bytes, reason="/clear")
        except (discord.HTTPException, FileNotFoundError):
            pass

        self.stop()

    @discord.ui.button(label="Abbrechen", style=discord.ButtonStyle.secondary)
    async def no(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            return await interaction.response.send_message("Nicht für dich.", ephemeral=True)
        await interaction.response.edit_message(content="Abgebrochen.", view=None)
        self.stop()


@tree.command(name="clear", description="Löscht alle Kanäle, Kategorien und Rollen")
@app_commands.guild_only()
@app_commands.default_permissions(administrator=True)
async def clear(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message("Nur Admins.", ephemeral=True)

    await interaction.response.send_message(
        "⚠️ Wirklich ALLE Kanäle, Kategorien und Rollen löschen lol? Das geht nicht rückgängig.",
        view=Confirm(interaction.user.id),
        ephemeral=True,
    )


@tree.command(name="message", description="Sendet eine Nachricht als Bot in diesen Kanal")
@app_commands.describe(text="Der Text, der gesendet werden soll")
@app_commands.default_permissions(administrator=True)
async def message(interaction: discord.Interaction, text: str):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message("Nur Admins.", ephemeral=True)

    await interaction.channel.send(text)
    await interaction.response.send_message("Gesendet.", ephemeral=True)


@tree.command(name="dm", description="Sendet einer Person eine private Nachricht über den Bot")
@app_commands.describe(user="Die Person, die die Nachricht bekommen soll", text="Der Text der Nachricht")
@app_commands.default_permissions(administrator=True)
async def dm(interaction: discord.Interaction, user: discord.Member, text: str):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message("Nur Admins.", ephemeral=True)

    try:
        await user.send(text)
        await interaction.response.send_message(f"Nachricht an {user.display_name} gesendet.", ephemeral=True)
    except discord.Forbidden:
        await interaction.response.send_message(f"Konnte {user.display_name} keine DM senden (DMs deaktiviert).", ephemeral=True)


@client.event
async def on_ready():
    await tree.sync()
    print(f"Eingeloggt als {client.user}")


client.run(TOKEN)
