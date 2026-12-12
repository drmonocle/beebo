from interactions import OptionType, Attachment, File, slash_option, listen, slash_command, SlashContext, SlashCommandChoice, StringSelectMenu, StringSelectOption, Button, ButtonStyle, Modal, ModalContext, ShortText, ActionRow
from interactions.api.events import Component, ModalCompletion
from private.config import token
import interactions
import asyncio
import os
import aiohttp
import ast
import random
import datetime
from interactions.ext.paginators import Paginator
import interactions.client.utils


########## MOVIES ##########

user_ids = {}
current_roll = 0


@slash_command(name="add-movie", description="Add a movie to Beebo's brain matrix")
async def my_command_function(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Movie",
            custom_id="movie_text",
            required=True,
            placeholder="Movie name here",
            max_length=50,
        ),
        title="Movie Suggestion",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    user_ids[modal_ctx.author.username] = modal_ctx.author.id
    movie_text = modal_ctx.responses["movie_text"].strip()
    if not movie_text:
        await modal_ctx.send("Movie name can't be empty.", ephemeral=True, silent=True)
        return
    newtitle = movie_text.lower()
    newyear = ""
    if len(newtitle) >= 7 and newtitle.endswith(")") and newtitle[-6] == "(" and newtitle[-5:-1].isdigit():
        newyear = newtitle[-5:-1]
        newtitle = newtitle[:-6].strip()
    with open("movie-list5.txt", "r") as f1:
        movie_list = f1.readlines()
    for i in movie_list:
        if not i.strip():
            continue
        old = i.strip().rsplit(": added by ", 1)[0]
        if "XMAS MOVIE -" in old:
            old = old.split("XMAS MOVIE -", 1)[1]
        elif "-" in old and old[:3].isdigit() and old[3:4] == " ":
            old = old.split("-", 1)[1]
        old = old.strip().lower()
        oldyear = ""
        if len(old) >= 7 and old.endswith(")") and old[-6] == "(" and old[-5:-1].isdigit():
            oldyear = old[-5:-1]
            old = old[:-6].strip()
        if old == newtitle and (not newyear or not oldyear or newyear == oldyear):
            alreadythere = i.strip()
            await modal_ctx.send(f"That movie is already in Beebo's brain: {alreadythere}", ephemeral=True, silent=True)
            return
    with open("archive.txt", "r") as fa:
        archive_list = fa.readlines()
    for i in archive_list:
        if not i.strip():
            continue
        old = i.strip().rsplit(": added by ", 1)[0]
        if "XMAS MOVIE -" in old:
            old = old.split("XMAS MOVIE -", 1)[1]
        elif "-" in old and old[:3].isdigit() and old[3:4] == " ":
            old = old.split("-", 1)[1]
        old = old.strip().lower()
        oldyear = ""
        if len(old) >= 7 and old.endswith(")") and old[-6] == "(" and old[-5:-1].isdigit():
            oldyear = old[-5:-1]
            old = old[:-6].strip()
        if old == newtitle and (not newyear or not oldyear or newyear == oldyear):
            alreadythere = i.strip()
            await modal_ctx.send(f"Beebo already watched and archived that movie: {alreadythere}", ephemeral=True, silent=True)
            return
    x = str(random.randint(100, 999))
    used_ids = [i.split()[0] for i in movie_list if i.strip()]
    while x in used_ids:
        x = str(random.randint(100, 999))
    prefix = "\n" if movie_list and not movie_list[-1].endswith("\n") else ""
    with open("movie-list5.txt", "a") as f:
        f.write(f"{prefix}{x}  -  {movie_text}: added by {modal_ctx.author.username}\n")
    with open("movie-users.txt", "r") as f2:
        u_lines = f2.readlines()
    if str(modal_ctx.author.username) in [u.strip() for u in u_lines]:
        print("user already in list")
    else:
        uprefix = "\n" if u_lines and not u_lines[-1].endswith("\n") else ""
        with open("movie-users.txt", "a") as f3:
            f3.write(f"{uprefix}{modal_ctx.author.username}\n")
    await modal_ctx.send(f"Movie added by {modal_ctx.author.display_name}: {x}  -  {movie_text}", ephemeral=False, silent=True)

@slash_command(name="add-christmas-movie", description="Add a Christmas movie to Beebo's brain matrix")
async def my_command_function2(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Christmas",
            custom_id="christmas_text",
            required=True,
            placeholder="Christmas movie name here",
            max_length=50,
        ),
        title="Christmas Movie Suggestion",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    user_ids[modal_ctx.author.username] = modal_ctx.author.id
    christmas_text = modal_ctx.responses["christmas_text"].strip()
    if not christmas_text:
        await modal_ctx.send("Movie name can't be empty.", ephemeral=True, silent=True)
        return
    newtitle = christmas_text.lower()
    newyear = ""
    if len(newtitle) >= 7 and newtitle.endswith(")") and newtitle[-6] == "(" and newtitle[-5:-1].isdigit():
        newyear = newtitle[-5:-1]
        newtitle = newtitle[:-6].strip()
    with open("movie-list5.txt", "r") as f1:
        christmas_list = f1.readlines()
    for i in christmas_list:
        if not i.strip():
            continue
        old = i.strip().rsplit(": added by ", 1)[0]
        if "XMAS MOVIE -" in old:
            old = old.split("XMAS MOVIE -", 1)[1]
        elif "-" in old and old[:3].isdigit() and old[3:4] == " ":
            old = old.split("-", 1)[1]
        old = old.strip().lower()
        oldyear = ""
        if len(old) >= 7 and old.endswith(")") and old[-6] == "(" and old[-5:-1].isdigit():
            oldyear = old[-5:-1]
            old = old[:-6].strip()
        if old == newtitle and (not newyear or not oldyear or newyear == oldyear):
            alreadythere = i.strip()
            await modal_ctx.send(f"That movie is already in Beebo's brain: {alreadythere}", ephemeral=True, silent=True)
            return
    with open("archive.txt", "r") as fa:
        archive_list = fa.readlines()
    for i in archive_list:
        if not i.strip():
            continue
        old = i.strip().rsplit(": added by ", 1)[0]
        if "XMAS MOVIE -" in old:
            old = old.split("XMAS MOVIE -", 1)[1]
        elif "-" in old and old[:3].isdigit() and old[3:4] == " ":
            old = old.split("-", 1)[1]
        old = old.strip().lower()
        oldyear = ""
        if len(old) >= 7 and old.endswith(")") and old[-6] == "(" and old[-5:-1].isdigit():
            oldyear = old[-5:-1]
            old = old[:-6].strip()
        if old == newtitle and (not newyear or not oldyear or newyear == oldyear):
            alreadythere = i.strip()
            await modal_ctx.send(f"Beebo already watched and archived that movie: {alreadythere}", ephemeral=True, silent=True)
            return
    x = str(random.randint(100, 999))
    used_ids = [i.split()[0] for i in christmas_list if i.strip()]
    while x in used_ids:
        x = str(random.randint(100, 999))
    prefix = "\n" if christmas_list and not christmas_list[-1].endswith("\n") else ""
    with open("movie-list5.txt", "a") as f:
        f.write(f"{prefix}{x}  -  XMAS MOVIE -  {christmas_text}: added by {modal_ctx.author.username}\n")
    with open("christmas-users.txt", "r") as f2:
        u_lines = f2.readlines()
    if str(modal_ctx.author.username) in [u.strip() for u in u_lines]:
        print("user already in list")
    else:
        uprefix = "\n" if u_lines and not u_lines[-1].endswith("\n") else ""
        with open("christmas-users.txt", "a") as f3:
            f3.write(f"{uprefix}{modal_ctx.author.username}\n")
    await modal_ctx.send(f"Christmas movie added by {modal_ctx.author.display_name}: {x}  - {christmas_text}", ephemeral=False, silent=True)

@slash_command(name="list-movie", description="List all movies in Beebo's brain")
@slash_option(
    name="filter",
    description="Which movies to list",
    required=False,
    opt_type=OptionType.STRING,
    choices=[
        SlashCommandChoice(name="Regular Movies", value="regular"),
        SlashCommandChoice(name="Christmas Movies", value="christmas"),
        SlashCommandChoice(name="Watched Archive", value="archived"),
        SlashCommandChoice(name="My Movies", value="mine"),
        SlashCommandChoice(name="All Movies", value="all"),
    ]
)
async def movie_list(ctx: SlashContext, filter: str = "regular"):
    clean_list = []
    if filter == "archived":
        with open("archive.txt", "r") as f:
            clean_list = [i.strip() for i in f.readlines() if i.strip()]
    else:
        with open("movie-list5.txt", "r") as f:
            lines = [i.strip() for i in f.readlines() if i.strip()]
        if filter == "regular":
            clean_list = [i for i in lines if "XMAS MOVIE" not in i]
        elif filter == "christmas":
            clean_list = [i for i in lines if "XMAS MOVIE" in i]
        elif filter == "mine":
            mine_list = [i for i in lines if i.endswith(f": added by {ctx.author.username}")]
            reg_count = len([i for i in mine_list if "XMAS MOVIE" not in i])
            if mine_list:
                clean_list = [f"--- You have {reg_count} regular movie(s) in the pool (3 needed for /roll-movie) ---"] + mine_list
        else:
            clean_list = lines
    if not clean_list:
        await ctx.send("Nothing found in that part of Beebo's brain.", ephemeral=True, silent=True)
        return
    paginator = Paginator.create_from_list(bot, clean_list, page_size=2000)
    await paginator.send(ctx, ephemeral=True, silent=True)

@slash_command(name="roll-movie", description="Extract a movie from Beebo's brain")
async def movie_roll(ctx: SlashContext):
    global current_roll
    current_roll += 1
    my_roll = current_roll
    user_ids[ctx.author.username] = ctx.author.id
    first_send = True
    channel = ctx.channel
    with open("movie-users.txt", "r") as f1:
        user_list = list(dict.fromkeys([u.strip() for u in f1.readlines() if u.strip()]))
    while user_list:
        if current_roll != my_roll:
            return
        randomuser = random.choice(user_list)
        print(randomuser)
        with open("movie-list5.txt", "r") as f2:
            movie_list = [i.strip() for i in f2.readlines() if i.strip()]
        randomuserslist = [i for i in movie_list if i.endswith(f": added by {randomuser}") and "XMAS MOVIE" not in i]
        if len(randomuserslist) < 3:
            user_list.remove(randomuser)
            skip_text = f"Beebo chose {randomuser}, but they haven't added enough movies (three) to be considered by His grace. Beebo will roll again"
            if first_send:
                await ctx.send(skip_text)
                first_send = False
            else:
                if channel is None:
                    channel = await bot.fetch_channel(ctx.channel_id)
                await channel.send(skip_text)
            continue
        randommovie = randomuserslist[random.randint(0, len(randomuserslist)-1)]
        justthemovie = randommovie.rsplit(": added by ", 1)[0]
        target_id = user_ids.get(randomuser)
        if not target_id:
            try:
                for u in list(bot.cache.user_cache.values()):
                    if getattr(u, "username", "").lower() == randomuser.lower():
                        target_id = u.id
                        user_ids[randomuser] = target_id
                        break
            except BaseException:
                pass
        if not target_id and ctx.guild_id:
            try:
                found_members = await asyncio.wait_for(bot.http.search_guild_members(ctx.guild_id, query=randomuser, limit=10), timeout=1.2)
                for m in found_members:
                    mu = m.get("user", {})
                    if mu.get("username") and mu.get("id"):
                        user_ids[mu["username"]] = mu["id"]
                        if mu["username"].lower() == randomuser.lower():
                            target_id = mu["id"]
            except BaseException:
                pass
        if not target_id and ctx.channel_id:
            try:
                recent_msgs = await asyncio.wait_for(bot.http.get_channel_messages(ctx.channel_id, limit=100), timeout=1.2)
                for m in recent_msgs:
                    im = m.get("interaction_metadata") or {}
                    candidates = [m.get("author"), im.get("user"), (im.get("triggering_interaction_metadata") or {}).get("user"), (m.get("interaction") or {}).get("user")] + (m.get("mentions") or [])
                    for u in candidates:
                        if u and u.get("username") and u.get("id"):
                            user_ids[u["username"]] = u["id"]
                            if u["username"].lower() == randomuser.lower():
                                target_id = u["id"]
            except BaseException:
                pass
        ping_str = f"<@{target_id}>" if target_id else f"@{randomuser}"
        now_hour = datetime.datetime.now().hour
        if now_hour < 11:
            wait_seconds = 14400
            wait_label = "4 hours"
        elif now_hour < 16:
            wait_seconds = 7200
            wait_label = "2 hours"
        elif now_hour < 17:
            wait_seconds = 3600
            wait_label = "1 hour"
        else:
            wait_seconds = 1800
            wait_label = "30 minutes"
        yes_id = f"rsvp_yes_{my_roll}_{randomuser}"[:100]
        no_id = f"rsvp_no_{my_roll}_{randomuser}"[:100]
        rsvp_buttons = [
            ActionRow(
                Button(
                    style=ButtonStyle.GREEN,
                    label="I'll be there",
                    custom_id=yes_id,
                ),
                Button(
                    style=ButtonStyle.RED,
                    label="I won't be",
                    custom_id=no_id,
                )
            )
        ]
        rsvp_disabled = [
            ActionRow(
                Button(
                    style=ButtonStyle.GREEN,
                    label="I'll be there",
                    disabled=True,
                ),
                Button(
                    style=ButtonStyle.RED,
                    label="I won't be",
                    disabled=True,
                )
            )
        ]
        roll_text = f"From deep within the folds of Beebo's Brain, a Selection by {ping_str} is born:\n {justthemovie}\n({wait_label} to respond or Beebo rolls again)"
        if first_send:
            roll_msg = await ctx.send(roll_text, components=rsvp_buttons)
            first_send = False
        else:
            if channel is None:
                channel = await bot.fetch_channel(ctx.channel_id)
            roll_msg = await channel.send(roll_text, components=rsvp_buttons)
        async def check(component: Component) -> bool:
            user_ids[component.ctx.author.username] = component.ctx.author.id
            if current_roll != my_roll:
                return True
            is_target = (target_id and str(component.ctx.author.id) == str(target_id)) or (component.ctx.author.username.lower() == randomuser.lower())
            if not is_target:
                await component.ctx.send(f"Hands off! Only {randomuser} can answer for their movie.", ephemeral=True, silent=True)
                return False
            return True
        try:
            used: Component = await bot.wait_for_component(components=rsvp_buttons, check=check, timeout=wait_seconds)
        except BaseException:
            if roll_msg:
                try:
                    await roll_msg.edit(components=rsvp_disabled)
                except BaseException:
                    pass
            if current_roll != my_roll:
                return
            user_list.remove(randomuser)
            if user_list:
                if channel is None:
                    channel = await bot.fetch_channel(ctx.channel_id)
                await channel.send(f"{ping_str} didn't respond in {wait_label}. Beebo will roll again")
            continue
        await used.ctx.edit_origin(components=rsvp_disabled)
        if current_roll != my_roll:
            return
        if channel is None:
            channel = await bot.fetch_channel(ctx.channel_id)
        if used.ctx.custom_id == yes_id:
            await channel.send(f"{used.ctx.author.display_name} will be there! Tonight's movie is:\n {justthemovie}")
            return
        else:
            user_list.remove(randomuser)
            if user_list:
                await channel.send(f"{used.ctx.author.display_name} won't be there. Beebo will roll again")
            continue
    end_text = "Nobody in Beebo's brain was available (or had three movies) to roll!"
    if first_send:
        await ctx.send(end_text)
    else:
        if channel is None:
            channel = await bot.fetch_channel(ctx.channel_id)
        await channel.send(end_text)

@slash_command(name="beebo-my-christmas", description="Extract a Christmas movie from Beebo's brain")
async def movie_roll2(ctx: SlashContext):
    with open("christmas-users.txt", "r") as f1:
        user_list = list(dict.fromkeys([u.strip() for u in f1.readlines() if u.strip()]))
    with open("movie-list5.txt", "r") as f2:
        movie_list = [i.strip() for i in f2.readlines() if i.strip()]
    eligible_users = [u for u in user_list if any(i.endswith(f": added by {u}") and "XMAS MOVIE" in i for i in movie_list)]
    if not eligible_users:
        await ctx.send("No Christmas movies left in Beebo's brain!")
        return
    randomuser = random.choice(eligible_users)
    print(randomuser)
    randomuserslist = [i for i in movie_list if i.endswith(f": added by {randomuser}") and "XMAS MOVIE" in i]
    randommovie = randomuserslist[random.randint(0, len(randomuserslist)-1)]
    justthemovie = randommovie.rsplit(": added by ", 1)[0]
    await ctx.send(f"From deep within the folds of Beebo's Brain, a Christmas Miracle by {randomuser} is born:\n {justthemovie}")

@slash_command(name="del-movie", description="Partially lobotomize Beebo")
async def delete_movie(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Delete Movie",
            custom_id="movie_remove",
            required=True,
            placeholder="Movie # or title to search",
            max_length=50,
        ),
        title="Movie # or Title to Delete",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    user_ids[modal_ctx.author.username] = modal_ctx.author.id
    movie_remove = modal_ctx.responses["movie_remove"].strip()
    if not movie_remove:
        await modal_ctx.send("Please enter a movie # or title.", ephemeral=True, silent=True)
        return
    with open("movie-list5.txt", "r") as f:
        lines = f.readlines()
    matched_lines = []
    if movie_remove.isdigit() and len(movie_remove) == 3:
        id_matches = [idx for idx, line in enumerate(lines) if line.lstrip().startswith(movie_remove + " ")]
        if id_matches:
            owned = [idx for idx in id_matches if lines[idx].strip().endswith(f": added by {modal_ctx.author.username}")]
            if len(owned) == 1:
                target_idx = owned[0]
                moviestring = lines[target_idx].strip().rsplit(": added by ", 1)[0]
                with open(r"movie-list5.txt", "w") as f:
                    for idx, line in enumerate(lines):
                        if idx != target_idx:
                            f.write(line)
                await modal_ctx.send(f"Movie deleted by {modal_ctx.author.display_name}: {moviestring}", ephemeral=False, silent=True)
                return
            elif len(owned) > 1:
                matched_lines = [lines[idx] for idx in owned]
            else:
                moviestring = lines[id_matches[0]].strip().rsplit(": added by ", 1)[0]
                await modal_ctx.send(f"{modal_ctx.author.display_name} tried to remove {moviestring}, which does not belong to them. Shame them!", ephemeral=False, silent=True)
                return
        else:
            for line in lines:
                if not line.strip() or not line.strip().endswith(f": added by {modal_ctx.author.username}"):
                    continue
                title_part = line.strip().rsplit(": added by ", 1)[0]
                if "XMAS MOVIE -" in title_part:
                    title_part = title_part.split("XMAS MOVIE -", 1)[1]
                elif "-" in title_part and title_part[:3].isdigit() and title_part[3:4] == " ":
                    title_part = title_part.split("-", 1)[1]
                if any(w.strip("():!?.,") == movie_remove for w in title_part.split()):
                    matched_lines.append(line)
    else:
        for line in lines:
            if not line.strip() or not line.strip().endswith(f": added by {modal_ctx.author.username}"):
                continue
            title_part = line.strip().rsplit(": added by ", 1)[0]
            if "XMAS MOVIE -" in title_part:
                title_part = title_part.split("XMAS MOVIE -", 1)[1]
            elif "-" in title_part and title_part[:3].isdigit() and title_part[3:4] == " ":
                title_part = title_part.split("-", 1)[1]
            if movie_remove.lower() in title_part.lower():
                matched_lines.append(line)
    if not matched_lines:
        await modal_ctx.send(f"Couldn't find any movies added by you matching: {movie_remove}", ephemeral=True, silent=True)
        return
    shown_lines = matched_lines[:25]
    options = []
    for idx, line in enumerate(shown_lines):
        clean = line.strip()
        moviestring = clean.rsplit(": added by ", 1)[0]
        options.append(
            StringSelectOption(
                label=moviestring[:80],
                value=str(idx),
                description=f"added by {modal_ctx.author.username}"[:100],
            )
        )
    select_menu = StringSelectMenu(
        *options,
        placeholder="Select movie(s) to delete",
        min_values=1,
        max_values=len(options),
        custom_id=f"delete_select_{modal_ctx.id}",
    )
    prompt_text = f"Select your movie(s) matching '{movie_remove}' to delete:"
    if len(matched_lines) > 25:
        prompt_text += " (showing first 25)"
    await modal_ctx.send(prompt_text, components=select_menu, ephemeral=True, silent=True)
    async def check(component: Component) -> bool:
        return component.ctx.author.id == modal_ctx.author.id
    try:
        used: Component = await bot.wait_for_component(components=select_menu, check=check, timeout=60)
    except BaseException:
        await modal_ctx.edit(content="Delete selection timed out.", components=[])
        return
    chosen = [shown_lines[int(v)].strip() for v in used.ctx.values]
    with open("movie-list5.txt", "r") as f:
        fresh_lines = f.readlines()
    deleted_titles = []
    remaining = []
    for line in fresh_lines:
        clean = line.strip()
        if clean in chosen and clean.endswith(f": added by {modal_ctx.author.username}"):
            chosen.remove(clean)
            deleted_titles.append(clean.rsplit(": added by ", 1)[0])
        else:
            remaining.append(line)
    if deleted_titles:
        with open(r"movie-list5.txt", "w") as f:
            for line in remaining:
                f.write(line)
    await used.ctx.edit_origin(content=f"Deleted {len(deleted_titles)} movie(s).", components=[])
    if deleted_titles:
        announce = "\n".join([f"Movie deleted by {modal_ctx.author.display_name}: {t}" for t in deleted_titles])
        await modal_ctx.send(announce, ephemeral=False, silent=True)

@slash_command(name="archive-movie", description="Archive a watched movie")
async def delete_movie2(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Archive Movie",
            custom_id="movie_archive",
            required=True,
            placeholder="Movie # or title to search",
            max_length=50,
        ),
        title="Movie # or Title to Archive",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    movie_remove = modal_ctx.responses["movie_archive"].strip()
    if not movie_remove:
        await modal_ctx.send("Please enter a movie # or title.", ephemeral=True, silent=True)
        return
    with open("movie-list5.txt", "r") as f:
        lines = f.readlines()
    matched_lines = []
    if movie_remove.isdigit() and len(movie_remove) == 3:
        id_matches = [idx for idx, line in enumerate(lines) if line.lstrip().startswith(movie_remove + " ")]
        if len(id_matches) == 1:
            target_idx = id_matches[0]
            themovieinquestion = lines[target_idx]
            moviestring = themovieinquestion.strip().rsplit(": added by ", 1)[0]
            with open("archive.txt", "r") as fa:
                arch_lines = fa.readlines()
            aprefix = "\n" if arch_lines and not arch_lines[-1].endswith("\n") else ""
            with open("archive.txt", "a") as f1:
                f1.write(aprefix + themovieinquestion.rstrip("\r\n") + "\n")
            with open(r"movie-list5.txt", "w") as f:
                for idx, line in enumerate(lines):
                    if idx != target_idx:
                        f.write(line)
            await modal_ctx.send(f"Movie archived by {modal_ctx.author.display_name}: {moviestring}", ephemeral=False, silent=True)
            return
        elif len(id_matches) > 1:
            matched_lines = [lines[idx] for idx in id_matches]
        else:
            for line in lines:
                if not line.strip():
                    continue
                title_part = line.strip().rsplit(": added by ", 1)[0]
                if "XMAS MOVIE -" in title_part:
                    title_part = title_part.split("XMAS MOVIE -", 1)[1]
                elif "-" in title_part and title_part[:3].isdigit() and title_part[3:4] == " ":
                    title_part = title_part.split("-", 1)[1]
                if any(w.strip("():!?.,") == movie_remove for w in title_part.split()):
                    matched_lines.append(line)
    else:
        for line in lines:
            if not line.strip():
                continue
            title_part = line.strip().rsplit(": added by ", 1)[0]
            if "XMAS MOVIE -" in title_part:
                title_part = title_part.split("XMAS MOVIE -", 1)[1]
            elif "-" in title_part and title_part[:3].isdigit() and title_part[3:4] == " ":
                title_part = title_part.split("-", 1)[1]
            if movie_remove.lower() in title_part.lower():
                matched_lines.append(line)
    if not matched_lines:
        await modal_ctx.send(f"Couldn't find any movie matching: {movie_remove}", ephemeral=True, silent=True)
        return
    shown_lines = matched_lines[:25]
    options = []
    for idx, line in enumerate(shown_lines):
        clean = line.strip()
        moviestring = clean.rsplit(": added by ", 1)[0]
        addedby = clean.rsplit(": added by ", 1)[1] if ": added by " in clean else ""
        options.append(
            StringSelectOption(
                label=moviestring[:80],
                value=str(idx),
                description=(f"added by {addedby}"[:100] if addedby else None),
            )
        )
    select_menu = StringSelectMenu(
        *options,
        placeholder="Select movie(s) to archive",
        min_values=1,
        max_values=len(options),
        custom_id=f"archive_select_{modal_ctx.id}",
    )
    prompt_text = f"Select movie(s) matching '{movie_remove}' to archive:"
    if len(matched_lines) > 25:
        prompt_text += " (showing first 25)"
    await modal_ctx.send(prompt_text, components=select_menu, ephemeral=True, silent=True)
    async def check(component: Component) -> bool:
        return component.ctx.author.id == modal_ctx.author.id
    try:
        used: Component = await bot.wait_for_component(components=select_menu, check=check, timeout=60)
    except BaseException:
        await modal_ctx.edit(content="Archive selection timed out.", components=[])
        return
    chosen = [shown_lines[int(v)].strip() for v in used.ctx.values]
    with open("movie-list5.txt", "r") as f:
        fresh_lines = f.readlines()
    with open("archive.txt", "r") as fa:
        arch_lines = fa.readlines()
    aprefix = "\n" if arch_lines and not arch_lines[-1].endswith("\n") else ""
    removed_lines = []
    archived_titles = []
    remaining = []
    for line in fresh_lines:
        clean = line.strip()
        if clean in chosen:
            chosen.remove(clean)
            removed_lines.append(clean)
            archived_titles.append(clean.rsplit(": added by ", 1)[0])
        else:
            remaining.append(line)
    if removed_lines:
        with open("archive.txt", "a") as f1:
            for idx, rline in enumerate(removed_lines):
                f1.write((aprefix if idx == 0 else "") + rline + "\n")
        with open(r"movie-list5.txt", "w") as f:
            for line in remaining:
                f.write(line)
    await used.ctx.edit_origin(content=f"Archived {len(archived_titles)} movie(s).", components=[])
    if archived_titles:
        announce = "\n".join([f"Movie archived by {modal_ctx.author.display_name}: {t}" for t in archived_titles])
        await modal_ctx.send(announce, ephemeral=False, silent=True)


########## SHOWS ##########

@slash_command(name="add-show", description="Add a show to Beebo's brain matrix")
async def my_command_function3(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Show",
            custom_id="show_text",
            required=True,
            placeholder="Show name here",
            max_length=50,
        ),
        title="Show Suggestion",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    show_text = modal_ctx.responses["show_text"].strip()
    if not show_text:
        await modal_ctx.send("Show name can't be empty.", ephemeral=True, silent=True)
        return
    x = str(random.randint(100, 999))
    with open("show-list.txt", "r") as f1:
        show_list = f1.readlines()
    used_ids = [i.split()[0] for i in show_list if i.strip()]
    while x in used_ids:
        x = str(random.randint(100, 999))
    prefix = "\n" if show_list and not show_list[-1].endswith("\n") else ""
    with open("show-list.txt", "a") as f:
        f.write(f"{prefix}{x}  -  {show_text}: added by {modal_ctx.author.username}\n")
    with open("show-users.txt", "r") as f2:
        u_lines = f2.readlines()
    if str(modal_ctx.author.username) in [u.strip() for u in u_lines]:
        print("user already in list")
    else:
        uprefix = "\n" if u_lines and not u_lines[-1].endswith("\n") else ""
        with open("show-users.txt", "a") as f3:
            f3.write(f"{uprefix}{modal_ctx.author.username}\n")
    await modal_ctx.send(f"Show added by {modal_ctx.author.display_name}: {x}  -   {show_text}", ephemeral=False, silent=True)

@slash_command(name="list-shows", description="List all shows in Beebo's brain")
async def show_list(ctx: SlashContext):
    with open("show-list.txt", "r") as f:
        clean_list = [i.strip() for i in f.readlines() if i.strip()]
    if not clean_list:
        await ctx.send("Nothing found in that part of Beebo's brain.", ephemeral=True, silent=True)
        return
    paginator = Paginator.create_from_list(bot, clean_list, page_size=2000)
    await paginator.send(ctx, ephemeral=True, silent=True)

@slash_command(name="del-show", description="Partially lobotomize Beebo")
async def delete_show(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Delete Show",
            custom_id="show_remove",
            required=True,
            placeholder="The # of the show to delete. Use /list-shows to get #.",
            max_length=3,
        ),
        title="Show # to Delete",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    show_remove = modal_ctx.responses["show_remove"].strip()
    with open("show-list.txt", "r") as f:
        lines = f.readlines()
    matches = [idx for idx, line in enumerate(lines) if show_remove and line.lstrip().startswith(show_remove + " ")]
    if not matches:
        await modal_ctx.send(f"Couldn't find #{show_remove} in Beebo's brain.", ephemeral=True, silent=True)
        return
    owned = [idx for idx in matches if lines[idx].strip().endswith(f": added by {modal_ctx.author.username}")]
    if owned:
        target_idx = owned[0]
        showstring = lines[target_idx].strip().rsplit(": added by ", 1)[0]
        with open(r"show-list.txt", "w") as f:
            for idx, line in enumerate(lines):
                if idx != target_idx:
                    f.write(line)
        await modal_ctx.send(f"Show deleted by {modal_ctx.author.display_name}: {showstring}", ephemeral=False, silent=True)
    else:
        showstring = lines[matches[0]].strip().rsplit(": added by ", 1)[0]
        await modal_ctx.send(f"{modal_ctx.author.display_name} tried to remove {showstring}, which does not belong to them. Shame them!", ephemeral=False, silent=True)

@slash_command(name="roll-show", description="Extract a show from Beebo's brain")
async def show_roll(ctx: SlashContext):
    with open("show-users.txt", "r") as f1:
        user_list = list(dict.fromkeys([u.strip() for u in f1.readlines() if u.strip()]))
    with open("show-list.txt", "r") as f2:
        show_list = [i.strip() for i in f2.readlines() if i.strip()]
    while user_list:
        randomuser = random.choice(user_list)
        print(randomuser)
        randomuserslist = [i for i in show_list if i.endswith(f": added by {randomuser}")]
        if len(randomuserslist) >= 2:
            randomshow = randomuserslist[random.randint(0, len(randomuserslist)-1)]
            justtheshow = randomshow.rsplit(": added by ", 1)[0]
            await ctx.send(f"From deep within the folds of Beebo's Brain, a Selection by {randomuser} is born:\n {justtheshow}")
            return
        else:
            user_list.remove(randomuser)
            await ctx.send(f"Beebo chose {randomuser}, but they haven't added enough shows (two) to be considered by His grace. Beebo will roll again")
    await ctx.send("Nobody in Beebo's brain has enough shows (two) to roll!")

########## GAMES ##########


@slash_command(name="add-game", description="Add a game to Beebo's brain matrix")
async def add_game(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Game",
            custom_id="game_text",
            required=True,
            placeholder="Game name here",
            max_length=50,
        ),
        title="Game Suggestion",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    game_text = modal_ctx.responses["game_text"].strip()
    if not game_text:
        await modal_ctx.send("Game name can't be empty.", ephemeral=True, silent=True)
        return
    x = str(random.randint(100, 999))
    with open("game-list.txt", "r") as f:
        game_list = f.readlines()
    used_ids = [i.split()[0] for i in game_list if i.strip()]
    while x in used_ids:
        x = str(random.randint(100, 999))
    prefix = "\n" if game_list and not game_list[-1].endswith("\n") else ""
    with open("game-list.txt", "a") as f:
        f.write(f"{prefix}{x}  -  {game_text}: added by {modal_ctx.author.username}\n")
    with open("game-users.txt", "r") as f2:
        u_lines = f2.readlines()
    if str(modal_ctx.author.username) in [u.strip() for u in u_lines]:
        print("user already in list")
    else:
        uprefix = "\n" if u_lines and not u_lines[-1].endswith("\n") else ""
        with open("game-users.txt", "a") as f3:
            f3.write(f"{uprefix}{modal_ctx.author.username}\n")
    await modal_ctx.send(f"Game added by {modal_ctx.author.display_name}: {x}  -  {game_text}", ephemeral=False, silent=True)

@slash_command(name="list-game", description="List all games in Beebo's brain")
async def game_list(ctx: SlashContext):
    with open("game-list.txt", "r") as f:
        clean_list = [i.strip() for i in f.readlines() if i.strip()]
    if not clean_list:
        await ctx.send("Nothing found in that part of Beebo's brain.", ephemeral=True, silent=True)
        return
    paginator = Paginator.create_from_list(bot, clean_list, page_size=2000)
    await paginator.send(ctx, ephemeral=True, silent=True)

@slash_command(name="roll-game", description="Extract a game from Beebo's brain")
async def game_roll(ctx: SlashContext):
    with open("game-users.txt", "r") as f1:
        user_list = list(dict.fromkeys([u.strip() for u in f1.readlines() if u.strip()]))
    with open("game-list.txt", "r") as f2:
        game_list = [i.strip() for i in f2.readlines() if i.strip()]
    eligible_users = [u for u in user_list if any(i.endswith(f": added by {u}") for i in game_list)]
    if not eligible_users:
        await ctx.send("No games left in Beebo's brain!")
        return
    randomuser = random.choice(eligible_users)
    randomuserslist = [i for i in game_list if i.endswith(f": added by {randomuser}")]
    randomgame = randomuserslist[random.randint(0, len(randomuserslist)-1)]
    justthegame = randomgame.rsplit(": added by ", 1)[0]
    await ctx.send(f"From deep within the folds of Beebo's Brain, a Selection by {randomuser} is born:\n {justthegame}") 

@slash_command(name="del-game", description="Partially lobotomize Beebo")
async def delete_game(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Delete Game",
            custom_id="game_remove",
            required=True,
            placeholder="The # of the game to delete. Use /list-game to get #.",
            max_length=3,
        ),
        title="Game # to Delete",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    game_remove = modal_ctx.responses["game_remove"].strip()
    with open("game-list.txt", "r") as f:
        lines = f.readlines()
    matches = [idx for idx, line in enumerate(lines) if game_remove and line.lstrip().startswith(game_remove + " ")]
    if not matches:
        await modal_ctx.send(f"Couldn't find #{game_remove} in Beebo's brain.", ephemeral=True, silent=True)
        return
    owned = [idx for idx in matches if lines[idx].strip().endswith(f": added by {modal_ctx.author.username}")]
    if owned:
        target_idx = owned[0]
        gamestring = lines[target_idx].strip().rsplit(": added by ", 1)[0]
        with open(r"game-list.txt", "w") as f:
            for idx, line in enumerate(lines):
                if idx != target_idx:
                    f.write(line)
        await modal_ctx.send(f"Game deleted by {modal_ctx.author.display_name}: {gamestring}", ephemeral=False, silent=True)
    else:
        gamestring = lines[matches[0]].strip().rsplit(": added by ", 1)[0]
        await modal_ctx.send(f"{modal_ctx.author.display_name} tried to remove {gamestring}, which does not belong to them. Shame them!", ephemeral=False, silent=True)


########## MISCELLANEOUS ##########

# This function I used to move existing movies without unique IDs 
## to a new file while giving each movie a unique ID
# Keep this here in case I need to do it again

#@slash_command(name="transfer-movie", description="import new movies")
#async def transfermovie(ctx: SlashContext):
    #with open("movie-list.txt", "r") as f:
        #movie_list = f.readlines()
        #for i in movie_list:
            #x = str(random.randint(100, 999))
            #while x in i:
                #x = str(random.randint(100, 999))
            #with open("movie-list5.txt", "a") as f:
                #f.write(f"{x}  - " + i)


@slash_command(name="escape-the-pit", description="button")
async def my_button_function2(channel: SlashContext):
    buttons: list[ActionRow] = [
        ActionRow(
            Button(
                style=ButtonStyle.GREEN,
                label="I'd like to leave",
                custom_id="leave",
            ),
            Button(
                style=ButtonStyle.RED,
                label="Succumb to my Fate",
                custom_id="stay",
            )
        )
    ]
    buttonsdisabled: list[ActionRow] = [
        ActionRow(
            Button(
                style=ButtonStyle.GREEN,
                label="I'd like to leave",
                disabled=True
            ),
            Button(
                style=ButtonStyle.RED,
                label="Succumb to my Fate",
                disabled=True
            )
        )
    ]
    message = await channel.send("You're stuck in Beebo's folds!", components=buttons, silent=True)
    async def check(component: Component) -> bool:
        if component.ctx.custom_id == "leave" :
            await component.ctx.send(component.ctx.author.display_name + " narrowly escapes with their life", silent=True)
            return True
        elif component.ctx.custom_id == "stay" :
            await component.ctx.send(component.ctx.author.display_name + " is enveloped in His love", silent=True)
            return True
        return False
    try:
        used: Component = await bot.wait_for_component(components=buttons,check=check,timeout=15)
    except BaseException:
        print("Timed Out!")
    await message.edit(components=buttonsdisabled)

@slash_command(name="touch", description="button")
async def my_button_function(channel: SlashContext):
  # need to defer it, otherwise, it fails
  button = Button(
      custom_id="my_button_id",
      style=ButtonStyle.GREEN,
      label="touch me",
  )
  message = await channel.send("Click my button", components=button, silent=True)
  async def check(component: Component) -> bool:
    if component.ctx.author.username.__contains__("lkjasldkfjlkjsdf"):
      await component.ctx.send("Fuck you " + component.ctx.author.display_name, silent=True)
      return False
    else:
      await component.ctx.send("I love you " + component.ctx.author.display_name, silent=True)
      return False
  try:
    component: Component = await bot.wait_for_component(components=button,
                                                             check=check,
                                                             timeout=5)
  except BaseException:
    print("Timed Out!")
    button.disabled = True
    await message.edit(components=button)

@slash_command(name="search", description="Retrieve pointed data from Beebo's mind-meat-matricies")
async def lookup_stuff(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="search",
            custom_id="find_this",
            required=True,
            placeholder="Search for a movie or game",
            max_length=50,
        ),
        title="Lookup Something",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    find_this = modal_ctx.responses["find_this"].strip()
    if not find_this:
        await modal_ctx.send("Please enter something to search.", ephemeral=True, silent=True)
        return
    with open("game-list.txt", "r") as f:
        gameslines= f.readlines()
    with open("movie-list5.txt", "r") as d:
        movieslines = d.readlines()
    with open("show-list.txt", "r") as c:
        showlines= c.readlines()
    biglist = []
    for line in gameslines:
        if find_this.lower() in line.lower():
            biglist.append("GAME - " + line.strip())
            #await modal_ctx.send(f"Game: {line}", ephemeral=False, silent=True)
    for line in movieslines:
        if find_this.lower() in line.lower():
            biglist.append("MOVIE - " + line.strip())
            #await modal_ctx.send(f"Movie: {line}", ephemeral=False, silent=True)
    for line in showlines:
        if find_this.lower() in line.lower():
            biglist.append("TV SHOW - " + line.strip())
    if not biglist:
        await modal_ctx.send(f"Couldn't find: {find_this}", ephemeral=True, silent=True)
    else:
        paginator = Paginator.create_from_list(bot, [f"Records containing: {find_this}"] + biglist, page_size=2000)
        await paginator.send(modal_ctx, ephemeral=True, silent=True)

@slash_command(name="consent-to-beebo", description="Forego your free will")
async def consent(ctx: SlashContext):
    my_modal = Modal(
        ShortText(
            label="Consent",
            custom_id="consent_text",
            required=True,
            placeholder="I give my consent",
            max_length=50,
        ),
        title="Any last words as man with agency?",
    )
    await ctx.send_modal(modal=my_modal)
    modal_ctx: ModalContext = await ctx.bot.wait_for_modal(my_modal)
    user_ids[modal_ctx.author.username] = modal_ctx.author.id
    consent_text = modal_ctx.responses["consent_text"]
    await modal_ctx.send(f"Consent given by {modal_ctx.author.display_name} with the following message: {consent_text}", ephemeral=False, silent=True)
    with open("consent-users.txt", "r") as f2:
        u_lines = f2.readlines()
    if str(modal_ctx.author.username) in [u.strip() for u in u_lines]:
        print("user already in list")
    else:
        uprefix = "\n" if u_lines and not u_lines[-1].endswith("\n") else ""
        with open("consent-users.txt", "a") as f3:
            f3.write(f"{uprefix}{modal_ctx.author.username}\n")

@slash_command(name="choose-victim", description="Choose a participant for the dark games")
async def victim_roll(ctx: SlashContext):
    randomuser = "x"
    with open("consent-users.txt", "r") as f1:
        user_list = [u.strip() for u in f1.readlines() if u.strip()]
    if not user_list:
        await ctx.send("No victims have consented to Beebo yet.")
        return
    randomuser = random.choice(user_list)
    await ctx.send(f"Beebo chooses {randomuser}") 

@slash_command(name="burger", description="Tally burger")
@slash_option(
    name="attachment_option",
    description="Attachment Option",
    required=True,
    opt_type=OptionType.ATTACHMENT
)
async def add_burger(ctx: SlashContext, attachment_option: Attachment):
    with open("burgers.txt", "r") as f0:
        old_burgers = f0.readlines()
    bprefix = "\n" if old_burgers and not old_burgers[-1].endswith("\n") else ""
    with open("burgers.txt", "a") as f:
        f.write(f"{bprefix}{ctx.author.username}\n")
    burgerNumber = 0
    with open("burgers.txt", "r") as f1:
        for i in f1.readlines():
            if i.strip() == ctx.author.username:
                burgerNumber += 1
    await ctx.send(f"Burger added by {ctx.author.display_name}: Burger Tally = {burgerNumber} {attachment_option.url}", ephemeral=False, silent=True)

########## BOT START ##########

print('starting bot...')
bot = interactions.Client(token=token,
                          intents=interactions.Intents.MESSAGES)
bot.start()
