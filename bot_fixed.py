import os
import discord
from discord import app_commands

TOKEN = os.environ["TOKEN"]

intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@tree.command(name="setup", description="Erstellt die Botizo-Kategorie und den Kanal")
@app_commands.guild_only()
@app_commands.default_permissions(administrator=True)
async def setup(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message(
            "Nur Admins dürfen diesen Befehl nutzen.", ephemeral=True
        )

    guild = interaction.guild

    existing_category = discord.utils.get(
        guild.categories, name="Botizo is Here"
    )
    if existing_category:
        category = existing_category
    else:
        category = await guild.create_category("Botizo is Here")

    existing_channel = discord.utils.get(
        category.text_channels, name="Botizo.de"
    )
    if existing_channel:
        channel = existing_channel
    else:
        channel = await guild.create_text_channel(
            "Botizo.de", category=category
        )

    await interaction.response.send_message(
        f"Fertig! Kategorie und Kanal: {channel.mention}",
        ephemeral=True
    )


@tree.command(name="message", description="Sendet eine Nachricht als Bot in diesen Kanal")
@app_commands.describe(text="Der Text, der gesendet werden soll")
@app_commands.default_permissions(administrator=True)
async def message(interaction: discord.Interaction, text: str):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message(
            "Nur Admins.", ephemeral=True
        )

    await interaction.channel.send(text)
    await interaction.response.send_message("Gesendet.", ephemeral=True)


@tree.command(name="dm", description="Sendet einer Person eine private Nachricht über den Bot")
@app_commands.describe(
    user="Die Person, die die Nachricht bekommen soll",
    text="Der Text der Nachricht"
)
@app_commands.default_permissions(administrator=True)
async def dm(interaction: discord.Interaction, user: discord.Member, text: str):
    if not interaction.user.guild_permissions.administrator:
        return await interaction.response.send_message(
            "Nur Admins.", ephemeral=True
        )

    try:
        await user.send(text)
        await interaction.response.send_message(
            f"Nachricht an {user.display_name} gesendet.", ephemeral=True
        )
    except discord.Forbidden:
        await interaction.response.send_message(
            f"Konnte {user.display_name} keine DM senden (DMs deaktiviert).",
            ephemeral=True
        )


@client.event
async def on_ready():
    await tree.sync()
    print(f"Eingeloggt als {client.user}")


client.run(TOKEN)
