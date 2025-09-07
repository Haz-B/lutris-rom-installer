
import os
import fnmatch
import caseconverter 
import subprocess
import time
import pyautogui
import glob
import argparse
import pathlib

# Parser
parser = argparse.ArgumentParser(
    description = "Python script to batch install games"
)

parser.add_argument(
    "dir", 
    type= pathlib.Path, 
    help = "The directory to scan for games"
)

parser.add_argument(
    "-r", "--runner", 
    choices = [
        "autodetect",
        "ags",
        "atari800",
        "basilisk",
        "browser",
        "cemu",
        "citra",
        "colem",
        "desmume",
        "dgen",
        "dolphin",
        "dosbox",
        "duckstation",
        "easyrpg",
        "flatpak",
        "frotz",
        "fsuae",
        "hatari",
        "jzintv",
        "libretro",
        "linux",
        "mame",
        "mednafen",
        "melonds",
        "mgba",
        "microm8",
        "minivmac",
        "mupen64plus",
        "o2em",
        "osmose",
        "pcem",
        "pcsx2",
        "pico-8",
        "ppsspp",
        "redream",
        "reicast",
        "rosaliesmupengui",
        "rpcs3",
        "ruffle",
        "ryujinx",
        "scummvm",
        "sheepshaver",
        "snes9x",
        "speccy",
        "steam",
        "stella",
        "supermodel",
        "tic-80",
        "vice",
        "virtualjaguar",
        "vita3k",
        "web",
        "wine",
        "xemu",
        "yuzu",
        "zdoom"
    ],
    default = ["autodetect"],
    action = "append",
    help = "The runner(s) to install games on. If left empty, will autodetect and install all games. Only the first runner would be used for each particular platform."
)

parser.add_argument(
    "--core",
    choices = [
        "autodetect",
        "2048",
        "3dengine",
        "81",
        "a5200",
        "advanced_tests",
        "anarch",
        "applewin",
        "ardens",
        "arduous",
        "atari800",
        "azahar",
        "b2",
        "bennugd",
        "bk",
        "blastem",
        "bluemsx",
        "bnes",
        "boom3",
        "boom3_xp",
        "boytacean",
        "bsnes2014_accuracy",
        "bsnes2014_balanced",
        "bsnes2014_performance",
        "bsnes_cplusplus98",
        "bsnes_hd_beta",
        "bsnes-jg",
        "bsnes",
        "bsnes_mercury_accuracy",
        "bsnes_mercury_balanced",
        "bsnes_mercury_performance",
        "cannonball",
        "cap32",
        "cdi2015",
        "chailove",
        "chimerasnes",
        "citra2018",
        "citra_canary",
        "citra",
        "clownmdemu",
        "core_info.refresh",
        "craft",
        "crocods",
        "cruzes",
        "daphne",
        "desmume2015",
        "desmume",
        "dice",
        "dinothawr",
        "directxbox",
        "dirksimple",
        "dolphin_launcher",
        "dolphin",
        "dosbox_core",
        "dosbox",
        "dosbox_pure",
        "dosbox_svn_ce",
        "dosbox_svn",
        "DoubleCherryGB",
        "doukutsu_rs",
        "duckstation",
        "easyrpg",
        "ecwolf",
        "emuscv",
        "emux_chip8",
        "emux_gb",
        "emux_nes",
        "emux_sms",
        "ep128emu_core",
        "fake08",
        "fbalpha2012_cps1",
        "fbalpha2012_cps2",
        "fbalpha2012_cps3",
        "fbalpha2012",
        "fbalpha2012_neogeo",
        "fbneo_cps12",
        "fbneo",
        "fbneo_neogeo",
        "fceumm",
        "ffmpeg",
        "fixgb",
        "fixnes",
        "flycast_gles2",
        "flycast",
        "fmsx",
        "freechaf",
        "freeintv",
        "freej2me",
        "frodo",
        "fsuae",
        "fuse",
        "galaksija",
        "gam4980",
        "gambatte",
        "gearboy",
        "gearcoleco",
        "geargrafx",
        "gearsystem",
        "genesis_plus_gx",
        "genesis_plus_gx_wide",
        "geolith",
        "gme",
        "gong",
        "gpsp",
        "gw",
        "handy",
        "hatari",
        "hbmame",
        "higan_sfc_balanced",
        "higan_sfc",
        "holani",
        "imageviewer",
        "ishiiruka",
        "jaxe",
        "jumpnbump",
        "kronos",
        "lowresnx",
        "lutro",
        "m2000",
        "mame2000",
        "mame2003",
        "mame2003_midway",
        "mame2003_plus",
        "mame2009",
        "mame2010",
        "mame2015",
        "mame2016",
        "mamearcade",
        "mame",
        "mamemess",
        "mcsoftserve",
        "mednafen_gba",
        "mednafen_lynx",
        "mednafen_ngp",
        "mednafen_pce_fast",
        "mednafen_pce",
        "mednafen_pcfx",
        "mednafen_psx_hw",
        "mednafen_psx",
        "mednafen_saturn",
        "mednafen_snes",
        "mednafen_supafaust",
        "mednafen_supergrafx",
        "mednafen_vb",
        "mednafen_wswan",
        "melondsds",
        "melonds",
        "mesen",
        "mesen-s",
        "mess2015",
        "meteor",
        "mgba",
        "minivmac",
        "mojozork",
        "moonlight",
        "mpv",
        "mrboom",
        "mu",
        "mupen64plus_next_develop",
        "mupen64plus_next_gles2",
        "mupen64plus_next_gles3",
        "mupen64plus_next",
        "nekop2",
        "neocd",
        "nes",
        "nestopia",
        "noods",
        "np2kai",
        "numero",
        "nxengine",
        "o2em",
        "oberon",
        "onscripter",
        "onsyuri",
        "openlara",
        "open-source-notices.info",
        "opentyrian",
        "opera",
        "panda3ds",
        "parallel_n64_debug",
        "parallel_n64",
        "pascal_pong",
        "pcem",
        "pcsx1",
        "pcsx2",
        "pcsx_rearmed_interpreter",
        "pcsx_rearmed",
        "pcsx_rearmed_neon",
        "picodrive",
        "play",
        "pocketcdg",
        "pokemini",
        "potator",
        "ppsspp",
        "prboom",
        "prosystem",
        "puae2021",
        "puae",
        "puzzlescript",
        "px68k",
        "qemu",
        "quasi88",
        "quicknes",
        "race",
        "redbook",
        "reminiscence",
        "remotejoy",
        "retro8",
        "retrodream",
        "romcleaner",
        "rustation",
        "rvvm",
        "sameboy",
        "same_cdi",
        "sameduck",
        "scummvm",
        "sdlpal",
        "simcp",
        "smsplus",
        "snes9x2002",
        "snes9x2005",
        "snes9x2005_plus",
        "snes9x2010",
        "snes9x",
        "squirreljme",
        "stella2014",
        "stella2023",
        "stella",
        "stonesoup",
        "superbroswar",
        "swanstation",
        "syobonaction",
        "tamalibretro",
        "tempgba",
        "testaudio_callback",
        "testaudio_no_callback",
        "testaudio_playback_wav",
        "testgl_compute_shaders",
        "testgl_ff",
        "testgl",
        "testinput_buttontest",
        "test",
        "test_netplay",
        "testretroluxury",
        "testsw",
        "testsw_vram",
        "testvulkan_async_compute",
        "testvulkan",
        "tgbdual",
        "theodore",
        "thepowdertoy",
        "tic80",
        "tyrquake",
        "uae4arm",
        "ume2015",
        "uw8",
        "uxn",
        "uzem",
        "vaporspec",
        "vbam",
        "vba_next",
        "vecx",
        "vemulator",
        "vice_x128",
        "vice_x64dtv",
        "vice_x64",
        "vice_x64sc",
        "vice_xcbm2",
        "vice_xcbm5x0",
        "vice_xpet",
        "vice_xplus4",
        "vice_xscpu64",
        "vice_xvic",
        "vidtest",
        "vircon32",
        "virtualjaguar",
        "virtualxt",
        "vitaquake2",
        "vitaquake2-rogue",
        "vitaquake2-xatrix",
        "vitaquake2-zaero",
        "vitaquake3",
        "vitavoyager",
        "wasm4",
        "x1",
        "x64sdl",
        "xrick",
        "yabasanshiro",
        "yabause"
    ],
    default = ["autodetect"],
    help = "Libretro core(s) to use. Only the first specified will be used for each platform."
)

parser.add_argument(
    "-t", "--delays",
    type = float,
    action = "append",
    default = [1,1],
    help = "Delays between macro actions, in seconds"
)

group = parser.add_mutually_exclusive_group()

group.add_argument(
    "-d", "--delete-scripts",
    action = "store_true",
    help = "Delete the install script files after installation."
)

group.add_argument(
    "-s", "--no-install",
    action = "store_true",
    help = "Only create scripts, do not run installer macro."
)

parser.add_argument(
    "-i", "--installer-dir",
    type = pathlib.Path,
    default = pathlib.Path.cwd().joinpath(pathlib.Path("installer-files/")),
    help = "Folder to store install script files. ./installer-files/ by default."
)

parser.add_argument(
    "-v", "--verbose",
    action = "store_true",
    help = "Provides verbose console output"
)

""" parser.add_argument(
    "--timeout",
    type = float,
    default = 30,
    help = "Amount of time to wait for lutris to run before closing the program. Often due to malformed script."
) """

args = parser.parse_args()

if len(args.runner) > 1:
    args.runner.pop(0)
if len(args.core) > 1:
    args.runner.pop(0)
while len(args.delays) > 2:
    args.runner.pop(0)

extensions = {
    "nes": [
        "NES",
        "nes",
        ["mednafen", "libretro"],
        ["fceumm","emux_nes","nestopia","libretro"]
    ],
    "sfc": [
        "Super Nintendo",
        "snes",
        ["snes9x", "libretro"]
    ],
    "gb": [
        "Nintendo Game Boy",
        "gb",
        ["mgba", "libretro"]
    ],
    "gbc": [
        "Nintendo Game Boy Color",
        "gbc",
        ["mgba", "libretro"]
    ],
    "gba": [
        "Nintendo Game Boy Advance",
        "gba",
        ["mgba", "libretro"]
    ],
    "3ds": [
        "Nintendo 3DS",
        "3ds",
        ["citra", "libretro"]
    ],
    "nds": [
        "Nintendo DS",
        "nds",
        ["desmume", "melonds", "libretro"]
    ],


}

if args.verbose:    
    print("Scanning directory..\n\n")

for game_file in [file for file in args.dir.rglob("*") if file.is_file]:
    extension = game_file.suffix[1:]
    if extension in extensions:
        if not any(runner in args.runner for runner in extensions[extension][2]) and not "autodetect" in args.runner:
            continue
        if args.verbose:
            print(f"Found file {str(game_file)}\n\n")
        game_file_path = str(game_file.absolute())
        game_name = caseconverter.titlecase(game_file.stem)
        install_file_name = caseconverter.kebabcase(game_file.stem) + ".yml"
        game_slug = caseconverter.kebabcase(game_name)
        game_platform = extensions[extension][0]
        libretro_core = ""
        game_runner = ""
        if "autodetect" in args.runner:
            game_runner = extensions[extension][2][0]
            if args.verbose:
                print(f"Auto selected runner: {game_runner}\n\n")
        else:        
            for runner in args.runner:
                if runner in extensions[extension][2]:
                    game_runner = runner
                if args.verbose:
                    print(f"Selected runner: {game_runner}\n\n")
                    break
            if game_runner == "libretro":
                if "autodetect" in args.core:
                    libretro_core = extensions[extension][3][0]
                    if args.verbose:
                        print(f"Auto selected core: {libretro_core}\n\n")
                for core in args.core:
                    if core in extensions[extension][3]:
                        libretro_core = core
                    if args.verbose:
                        print(f"Selected core: {libretro_core}\n\n")
                        break
            
    else:
        break
    installer_slug = game_slug + "-" + extensions[extension][1]

    
    install_file = args.installer_dir.joinpath(install_file_name)
    install_file_path = str(install_file.absolute())
    if args.verbose:
        print(f"Creating installer file: {install_file}\n\n")
    install_file.parent.mkdir(exist_ok=True, parents=True)
    install_file.write_text(
         (f"game_slug: \"{game_slug}\"\n"
            f"name: \"{game_name}\"\n"
            f"runner: \"{game_runner}\"\n"
            f"slug: \"{installer_slug}\"\n"
            f"version: \"{game_platform}\"\n\n"   
            "script:\n"
            "    game:\n"
            f"      core: \"{libretro_core}\"\n"
            f"      main_file: \"{game_file_path}\"\n\n"    
            f"version: \"{extensions[extension][1]}\""
         )
    )
    if args.verbose:
        print(f"Finished writing installer file: {install_file}\n\n")

    # macro 
    if not args.no_install:
        if args.verbose:
            print(f"Starting lutris..\n\n  $ lutris -i \"{install_file_path}\" \n\n")
        os.system(f"lutris -i \"{install_file_path}\"")
        time.sleep(args.delays[0])
        with pyautogui.hold('shift'):
            pyautogui.press('tab', presses = 3)
        pyautogui.press('enter')
        time.sleep(args.delays[1])
        pyautogui.press('enter')
        if args.verbose:
            print(f"Finished install\n\n")
    else:
        print("no-install: Skipping installation")

    if args.delete_scripts:
        install_file.unlink()

if args.delete_scripts:
    args.installer_dir.unlink()

if args.verbose:
    print("Finished all installations")