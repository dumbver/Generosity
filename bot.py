"""
Simple Discord bot with a $help command that shows a category menu.
User picks a category from a dropdown, and the bot shows the info for that category.

Setup:
1. pip install -r requirements.txt
2. Create a .env file with: DISCORD_TOKEN=your_token_here
3. Edit CATEGORIES below with your own content
4. python bot.py
"""

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True  # required to read "$help" etc.

bot = commands.Bot(command_prefix="^", intents=intents, help_command=None)
# help_command=None disables discord.py's built-in help so we can use our own


# ---------------------------------------------------------------------------
# EDIT THIS SECTION — add your own categories and content
# ---------------------------------------------------------------------------
# Each category is a dropdown option. label = option text, description = short
# blurb shown under the label in the dropdown, content = what shows up when
# they select it (supports markdown, multiple lines, links, etc.)

# Each top-level category can be one of two shapes:
#
# 1. LEAF category (no subcategories) — clicking it shows content directly:
#    "sports": {
#        "label": "Sports",
#        "emoji": "⚽",
#        "description": "One-stop link for sports.",
#        "content": "Put your sports link/text here.",
#    }
#
# 2. PARENT category (has subcategories) — clicking it opens a second
#    dropdown listing the subcategories below. Each subcategory works just
#    like a leaf category (label / description / content).
#    "anime": {
#        "label": "Anime",
#        "emoji": "🎌",
#        "description": "Pick a sub-category.",
#        "subcategories": {
#            "sub1": {"label": "Sub-category 1", "description": "...", "content": "..."},
#            ...
#        },
#    }
#
# Rename every "Sub-category N" label below and fill in "content" with your
# own text/links. Discord limits: dropdown descriptions ≤ 100 characters,
# max 25 options per dropdown.

def _placeholder_subs(n: int) -> dict:
    """Generates n generic placeholder subcategories: sub1, sub2, ..."""
    return {
        f"sub{i}": {
            "label": f"Sub-category {i}",
            "description": "Replace with your own description.",
            "content": "Replace with your own text/links.",
        }
        for i in range(1, n + 1)
    }


CATEGORIES = {
    "all_purpose": {
        "label": "All Purpose",
        "emoji": "🌐",
        "description": "Torrent search engines, aggregators, and DHT crawlers work together to collect public content.",
        "subcategories": {
        "sub1": {
            "label": "Direct Downloads",
            "description": "Millions of free books, films, songs, and more are available at this nonprofit library.",
            "content": "[Internet Archive](https://archive.org/).",
        },
        "sub2": {
            "label": "Torrents",
            "description": "Features a wide genre library, robust seeding, and is known as the most comprehensive public tracker..",
            "content": "[RuTracker](https://rutracker.org/forum/index.php).",
        },
        "sub3": {
            "label": "Trackers Scene Data",
            "description": "This service displays trending data that has been gathered from numerous online sources.",
            "content": "[PreDB](https://predb.net/).",
        },
        },
    },
    "anime": {
        "label": "Anime",
        "emoji": "🎌",
        "description": "Japanese animated entertainment with diverse genres and vibrant art style.",
        "subcategories": {
            "sub1": {
                "label": "Databases & Tracking",
                "description": "Modern, feature-rich anime and manga tracking platform with a clean interface, advanced statistics, and social features",
                "content": "[AniList](https://anilist.co/)",
            },
            "sub2": {
                "label": "Desktop Applications",
                "description": "Feature-rich self-hosted anime server with library management, torrent streaming, transcoding, and AniList sync.",
                "content": "[Hayase](https://hayase.watch/)",
            },
            "sub3": {
                "label": "Direct Downloads",
                "description": "Automated DDL mirror service for most Nyaa and TokyoTosho releases. Reliable and fast downloads",
                "content": "[Anime Tosho](https://animetosho.org/)",
            },
            "sub4": {
                "label": "Streaming Sites",
                "description": "High-quality anime streaming in HD with English subtitles/dubbing and download options available",
                "content": "[Miruro](https://www.miruro.tv/)",
            },
            "sub5": {
                "label": "Torrent Sites",
                "description": "The most popular anime torrent site dedicated to East Asian media. Massive selection and active community.",
                "content": "[Nyaa](https://nyaa.si/)",
            },
        },
    },
    "books": {
        "label": "Books",
        "emoji": "📚",
        "description": "Manga, comics, and novels are mediums that combine text and images to convey information.",
        "subcategories": {
            "sub1": {
                "label": "Browser Reading",
                "description": "light novels and comics",
                "content": "[Novel Buddy](https://novelbuddy.com/)\n- [Batcave](https://batcave.biz/)",
            },
            "sub2": {
                "label": "Direct Downloads",
                "description": "Library Genesis, Sci-Hub, and Z-Library are among the sites included in this resilient search engine of shadow libraries.",
                "content": "[Anna's Archive](https://annas-archive.gl/)",
            },
            "sub3": {
                "label": "Manga",
                "description": "Comix is a modern online manga reading platform designed to bring fans closer to their favorite stories in a smarter and more personalized way.",
                "content": "[Comix](https://comix.to/)",
            },
            "sub4": {
                "label": "Manga Downloaders",
                "description": "Cross-platform manga and anime downloader allows you to save material for offline usage from a variety of websites.",
                "content": "[Haku Neko](https://hakuneko.download/)",
            },
            "sub5": {
                "label": "Search Engines",
                "description": "Users are helped by the search engine in finding free eBook downloads. It also allows switching to an Audiobook search function",
                "content": "[Rave Book Search](https://ravebooksearch.com/)",
            },
            "sub6": {
                "label": "Streaming",
                "description": "Provides a sizable library of audiobooks that may be downloaded or listened to internet by anybody.",
                "content": "[AudioAZ](https://audioaz.com/)",
            },
            "sub7": {
                "label": "Torrent Sites",
                "description": "Superb collection for audiobooks and shares a lot of content with MyAnonamouse. To download without an account, copy the info hash and paste it into your torrent client",
                "content": "[AudioBook Bay](https://audiobookbay.lu/)",
            },
        },
    },
    "emulators": {
        "label": "Emulators",
        "emoji": "🕹️",
        "description": "Simulating gaming console functions, while ROMs are digital game copies.",
        "subcategories": {
            "sub1": {
                "label": "Archive of Knowledge",
                "description": "Awesome list of emulators that are still active and regularly updated.",
                "content": "[Emulation General Wiki](https://emulation.gametechwiki.com/index.php/Main_Page)",
            },
            "sub2": {
                "label": "Browser Play",
                "description": "DM ME FOR MORE.",
                "content": "[Ssega](https://www.ssega.com/)",
            },
            "sub3": {
                "label": "Multisystem Emulators",
                "description": "DM ME FOR MORE",
                "content": "[Ares](Multisystem Emulators)",
            },
            "sub4": {
                "label": "Microsoft",
                "description": "Open-source program that allows users to play games on all operating systems.",
                "content": "[Xemu](https://xemu.app/)",
            },
            "sub5": {
                "label": "Nintendo",
                "description": "DM ME FOR MORE.",
                "content": "[Dolphin](https://dolphin-emu.org/)",
            },
            "sub6": {
                "label": "Sega",
                "description": "DM ME FOR MORE",
                "content": "[KEGA](https://www.carpeludum.com/kega-fusion/)",
            },
            "sub7": {
                "label": "Sony",
                "description": "DM ME FOR MORE",
                "content": "[ePSXe](https://www.epsxe.com/)\n- [PCSX2](https://pcsx2.net/)\n- [RPCS3](https://rpcs3.net/)\n- [Vita3K](https://vita3k.github.io/)",
            },
            "sub8": {
                "label": "Valve",
                "description": "Simplifies setup with configuration, bezel adjustments, hotkey assignments, and performance optimization.",
                "content": "[EmuDeck](https://www.emudeck.com/)\n- [SteamDeckPirates](https://www.reddit.com/r/SteamDeckPirates/)",
            },
            "sub9": {
                "label": "ROMs",
                "description": "DM ME FOR MORE",
                "content": "[AxeKin](https://axekin.com/)",
            },
            "sub10": {
                "label": "Torrents",
                "description": "Explore a vast collection of ROMs for PS1, PS2, PS3, PSP, Wii, 3DS, and more!",
                "content": "[BlueRoms](https://www.blueroms.ws/)",
            },
        },
    },
    "games": {
        "label": "Games",
        "emoji": "🎮",
        "description": "Electronic games played on a screen, involving interaction and challenges for entertainment.",
        "subcategories": {
            "sub1": {
                "label": "Browser Play",
                "description": "Array of free online games, accessible at any time and from any location.",
                "content": "[Games Frog](https://gamesfrog.com/)",
            },
            "sub2": {
                "label": "Direct Downloads",
                "description": "DM ME FOR MORE",
                "content": "[SteamRIP](https://steamrip.com/)",
            },
            "sub3": {
                "label": "Launchers",
                "description": "DM ME FOR MORE",
                "content": "[PlayNite](https://playnite.link/)",
            },
            "sub4": {
                "label": "Search Engines",
                "description": "High-performance search engine for verified game repacks and direct install releases. 25k+ curated links",
                "content": "[HizSearch](https://hizsearch.pages.dev/)",
            },
            "sub5": {
                "label": "Torrent Sites",
                "description": "Don't dm me for more",
                "content": "[Fitgirl](https://fitgirl-repacks.site/)",
            },
            "sub6": {
                "label": "Utilities & Trainers",
                "description": "DM ME FOR MORE",
                "content": "[Wand](https://wand.com/)",
            },
        },
    },
    "mobile": {
        "label": "Mobile",
        "emoji": "📱",
        "description": "Portable devices combining computing and telephone functions into a single OS like Android or iOS.",
        "subcategories": {
            "sub1": {
                "label": "App Stores & Catalog",
                "description": "Safe and unrestricted access to a plethora of Android APK downloads with zero costs",
                "content": "[APKMirror](https://www.apkmirror.com/)",
            },
            "sub2": {
                "label": "Modded Apps",
                "description": "DM ME FOR MORE",
                "content": "[Androeed](https://androeed.store/)",
            },
            "sub3": {
                "label": "Music Apps",
                "description": "DM ME FOR MORE",
                "content": "[xManager](https://www.xmanagerapp.com/)",
            },
            "sub4": {
                "label": "Streaming Apps",
                "description": "DM ME FOR MORE",
                "content": "[Streamio](https://www.stremio.com/)",
            },
            "sub5": {
                "label": "Reading Apps",
                "description": "DM ME FOR MORE",
                "content": "[Mihon](https://mihon.app/)",
            },
            "sub6": {
                "label": "Gaming Apps",
                "description": "DM ME FOR MORE",
                "content": "[RetroArch](https://www.retroarch.com/)",
            },
            "sub7": {
                "label": "Security & Privacy",
                "description": "Elevate your mobile experience by customizing apps through unique patches and modifications.",
                "content": "[ReVanced](https://revanced.app/)",
            },
            "sub8": {
                "label": "Utilities & Tools",
                "description": "Terminal emulator and Linux environment app providing powerful command-line interface.",
                "content": "[Termux](https://termux.dev/)",
            },
            "sub9": {
                "label": "Search & Discovery",
                "description": "Mirroring Google Play, users can search on it, providing a simple and efficient experience.",
                "content": "[Advanced Google Play Search](https://playsearch.kaki87.net/)",
            },
        },
    },
    "movies_tv": {
        "label": "Movies & TV",
        "emoji": "🎬",
        "description": "Visual storytelling to evoke emotions and engage viewers, reflecting the human experience.",
        "subcategories": {
            "sub1": {
                "label": "Desktop Applications",
                "description": "Stream movies, TV shows, and anime through torrents instantly with add-on support and library management",
                "content": "[Streamio](https://www.stremio.com/)",
            },
            "sub2": {
                "label": "Live TV & Sports",
                "description": "Free live TV from around the world",
                "content": "[FameLack](https://famelack.com//)",
            },
            "sub3": {
                "label": "Direct Downloads",
                "description": "DM ME FOR MORE",
                "content": "[Cinema Of The World](https://worldscinema.org/)",
            },
            "sub4": {
                "label": "East / South Asian Drama",
                "description": "Stream and download high-quality Asian dramas for free in excellent quality formats with English subtitles.",
                "content": "[Kisskh](https://kisskh.co/)",
            },
            "sub5": {
                "label": "Streaming Sites",
                "description": "TOO MANY DM ME NOW!!!",
                "content": "[1Shows](https://www.1shows.org/)",
            },
            "sub6": {
                "label": "Torrent Sites",
                "description": "Find and watch new episodes of favorite TV shows every day with reliable torrent releases and updates.",
                "content": "[EZTV](https://eztvx.to/)",
            },
        },
    },
    "music": {
        "label": "Music",
        "emoji": "🎵",
        "description": "Art of arranging sounds creates form, harmony, melody, rhythm, and expression.",
        "subcategories": {
            "sub1": {
                "label": "Browser Downloaders",
                "description": "Preserve music and videos you hold dear, free from intrusive advertisements",
                "content": "[Cobalt](https://cobalt.tools/)",
            },
            "sub2": {
                "label": "Desktop Downloaders",
                "description": "DM ME FOR MORE",
                "content": "[Spicetify](https://spicetify.app/)",
            },
            "sub3": {
                "label": "Direct Downloads",
                "description": "WAY TOO MANY DM ME",
                "content": "[This is just one of many](https://mp3vanced.online/)",
            },
            "sub4": {
                "label": "Knowledge & Tokens",
                "description": "Guides on downloading high-quality music files for free with specific tools",
                "content": "[FireHawk52](https://rentry.co/firehawk52)",
            },
            "sub5": {
                "label": "Streaming",
                "description": "idk",
                "content": "[MusicDEX](https://musicdex.org/)",
            },
        },
    },
    "software": {
        "label": "Software",
        "emoji": "💻",
        "description": "Multitude of computer programs, files, and data tailored for desktops.",
        "subcategories": {
            "sub1": {
                "label": "Audio Plugins",
                "description": "Focused on music production software, including DAWs, VST plugins, and sample libraries",
                "content": "[AudioZ](https://audioz.download/)",
            },
            "sub2": {
                "label": "Direct Downloads",
                "description": "Daily updated software with the aim of delivering a fast experience every day.",
                "content": "[CRACKSurl](https://cracksurl.com/)",
            },
            "sub3": {
                "label": "Fonts",
                "description": "Get fonts to design headlines, quotes, paragraphs, lists, and other text elements",
                "content": "[FontsHub](https://fontshub.pro/)",
            },
            "sub4": {
                "label": "macOS",
                "description": "Provides the freedom to download any desired application at no cost",
                "content": "[AppKed](https://www.macbed.com/)",
            },
            "sub5": {
                "label": "Guides & Search Engines",
                "description": "Super great tool for modifying Adobe applications on Windows 10 and 11.",
                "content": "[GenP](https://lemmy.dbzer0.com/c/GenP)",
            },
            "sub6": {
                "label": "Torrents",
                "description": "Adobe repacker for different applications that comes highly rated, and reliable.",
                "content": "[m0nkrus](https://monkrus.dvuzu.com/)",
            },
        },
    },
    "sports": {
        "label": "Sports",
        "emoji": "⚽",
        "description": "Competitive physical activities showcasing skill and entertainment for spectators.",
        "content": "[FMHY](https://fmhy.net/videopiracyguide#live-tv-sports)",
    },
    "tools": {
        "label": "Tools",
        "emoji": "🛠️",
        "description": "Activation aids, userscripts, download managers, assistants, extensions, and more.",
        "subcategories": {
            "sub1": {
                "label": "Adobe Software",
                "description": "Check locally installed Adobe app updates and find M0nkrus magnets for downloads and provides downloads for other Adobe apps not installed.",
                "content": "[Adobe Tracker](https://github.com/oSumAtrIX/m0nkrus-adobe-tracker)",
            },
            "sub2": {
                "label": "Archivers",
                "description": "Open-source tool supporting various compression, including the unique .7z format.",
                "content": "[7z](https://www.7-zip.org/)",
            },
            "sub3": {
                "label": "Automation & Servers",
                "description": "DM ME FOR MORE",
                "content": "[Jellyfin](https://jellyfin.org/)",
            },
            "sub4": {
                "label": "Download Managers",
                "description": "Boost download speed by 500%, resume broken downloads plus scheduling",
                "content": "[XDM](https://xtremedownloadmanager.com/)",
            },
            "sub5": {
                "label": "File Hosts",
                "description": "yes",
                "content": "[BuzzHeavier](https://buzzheavier.com/)",
            },
            "sub6": {
                "label": "File Hosts: Multi Uploaders",
                "description": "Automatically mirror files to selected hosting sites and receive a link for download",
                "content": "[Mirrored](https://www.mirrored.to/)",
            },
            "sub7": {
                "label": "File Transfers: P2P",
                "description": "Send files of any size directly from your device without the need to store them.",
                "content": "[ToffeeShare](https://toffeeshare.com/)",
            },
            "sub8": {
                "label": "Media Players",
                "description": "Super powerful player that supports essentially every format possible",
                "content": "[Content](8)",
            },
            "sub9": {
                "label": "Placeholder 9",
                "description": "Description 9",
                "content": "[VLC](https://www.videolan.org/)",
            },
            "sub10": {
                "label": "Remote Torrenting",
                "description": "Access torrents online, paste magnet links or open files to securely download",
                "content": "[Webtor](https://webtor.io/)",
            },
            "sub11": {
                "label": "Torrent Clients",
                "description": "Great open-source project, and it operates seamlessly on various platforms",
                "content": "[qBittorrent](https://www.qbittorrent.org/)",
            },
            "sub12": {
                "label": "Video Hosts",
                "description": "With a user-friendly panel, enjoy fast speeds for easy video management",
                "content": "[StreamTape](https://streamtape.com/)",
            },
            "sub13": {
                "label": "Windows / Office Activation",
                "description": "Har har",
                "content": "[MassGrave](https://massgrave.dev/)\n- [rg-adguard](https://files.rg-adguard.net/)",
            },
            "sub14": {
                "label": "YouTube Frontends",
                "description": "Awesome open-source project for YouTube that is customizable, and revolutionary",
                "content": "[Invidious](https://invidious.io/)\n- [Freetube](https://freetubeapp.io/)",
            },
        },
    },
    "others": {
        "label": "Others",
        "emoji": "❓",
        "description": "DM _b0r1ng aka me",
        "content": "DM _b0r1ng aka me",
    },
}
# ---------------------------------------------------------------------------


def make_content_embed(item: dict) -> discord.Embed:
    """Builds the final embed shown for a leaf item (has 'content')."""
    return discord.Embed(
        title=item["label"],
        description=item["content"],
        color=discord.Color.blurple(),
    )


class SubcategoryDropdown(discord.ui.Select):
    """Second-level dropdown, shown after picking a parent category."""

    def __init__(self, parent_key: str):
        self.parent_key = parent_key
        subs = CATEGORIES[parent_key]["subcategories"]
        options = [
            discord.SelectOption(
                label=sub["label"],
                description=sub["description"][:100],
                value=sub_key,
            )
            for sub_key, sub in subs.items()
        ]
        super().__init__(
            placeholder="Choose a sub-category...",
            min_values=1,
            max_values=1,
            options=options,
        )

    async def callback(self, interaction: discord.Interaction):
        sub = CATEGORIES[self.parent_key]["subcategories"][self.values[0]]
        await interaction.response.send_message(
            embed=make_content_embed(sub), ephemeral=True
        )


class SubcategoryView(discord.ui.View):
    def __init__(self, parent_key: str):
        super().__init__(timeout=120)
        self.add_item(SubcategoryDropdown(parent_key))


class HelpDropdown(discord.ui.Select):
    """Top-level dropdown listing every main category (max 25 options)."""

    def __init__(self):
        options = [
            discord.SelectOption(
                label=cat["label"],
                description=cat["description"][:100],  # Discord's 100 char limit
                emoji=cat.get("emoji"),
                value=key,
            )
            for key, cat in CATEGORIES.items()
        ]
        super().__init__(
            placeholder="Choose a category...",
            min_values=1,
            max_values=1,
            options=options,
        )

    async def callback(self, interaction: discord.Interaction):
        cat = CATEGORIES[self.values[0]]
        if "subcategories" in cat:
            # Parent category: send a second embed with its own dropdown
            embed = discord.Embed(
                title=cat["label"],
                description="Pick a sub-category below.",
                color=discord.Color.blurple(),
            )
            await interaction.response.send_message(
                embed=embed, view=SubcategoryView(self.values[0]), ephemeral=True
            )
        else:
            # Leaf category: show its content directly
            await interaction.response.send_message(
                embed=make_content_embed(cat), ephemeral=True
            )
        # ephemeral=True means only the person who picked sees it, not the whole channel


class HelpView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=120)  # dropdown stops working after 2 min
        self.add_item(HelpDropdown())


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (id: {bot.user.id})")


@bot.command(name="help")
async def help_command(ctx: commands.Context):
    embed = discord.Embed(
        title="Help Command",
        description="Yo, this is all the stuff I PERSONALLY RECCOMEND you to use.",
        color=discord.Color.blurple(),
    )
    for cat in CATEGORIES.values():
        embed.add_field(
            name=f"{cat.get('emoji', '')} {cat['label']}",
            value=cat["description"],
            inline=False,
        )
    await ctx.send(embed=embed, view=HelpView())


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit(
            "No token found. Create a .env file with DISCORD_TOKEN=your_token_here"
        )
    bot.run(TOKEN)
