import turtle
import webbrowser
from pathlib import Path

buttons = []
PROJECT_DIRECTORY = Path(__file__).resolve().parent
GIF_DIRECTORY = PROJECT_DIRECTORY / "gif images"

 
def album_button(artist, album, image_path, url, x, y):
    image_path = Path(image_path)
    if not image_path.is_absolute():
        image_path = GIF_DIRECTORY / image_path

    if not image_path.is_file():
        print(f"Could not find album image: {image_path}")
        return

    screen = turtle.Screen()
    shape_name = str(image_path.resolve())
    if shape_name not in screen.getshapes():
        screen.addshape(shape_name)
    
    btn = turtle.Turtle()
    btn.penup()
    btn.shape(shape_name)
    btn.goto(x, y)

    label = turtle.Turtle(visible=False)
    label.penup()
    label.goto(x, y + 155)
    above_cover = (f"{artist}'s '{album}'")
    label.write(above_cover, align="center", font=("Arial", 12, "bold"))
    def open_link(click_x, click_y):
        webbrowser.open(url)
    
    btn.onclick(open_link)
    buttons.append(btn)


def screen_setup():
    screen = turtle.Screen()
    screen.title("Music Album Selection Program")
    screen.bgcolor("white")
    screen.setup(width=800, height=600)

    root = screen.getcanvas().winfo_toplevel()
    root.attributes("-topmost", True)


def album_selection(album_image):
    screen = turtle.Screen()
    screen.title("Music Album Selection Program")
    screen.addshape(album_image)


def your_album_is(choice_pop, genre, artist, album):
    print(f"Your {choice_pop} {genre} album is {artist}'s '{album}'!")


def introduction():
    print("Welcome to the Music Album Selection Program!")
    print("Please select a music genre from the main menu below by typing the corresponding option.")
    print("After selecting a genre, you will be presented with sub-genres to choose from.")
    print("Click the album image to go to spotify page")
    #print("If you would like to get a description of the genre, type 'description' after selecting the genre.")


def show_menu():
    print("\n--- MAIN MENU ---")
    print("Classical")
    print("Country")
    print("Electronic")
    print("Folk")
    print("Hip-hop/Rap")
    print("Holiday")
    print("Jazz")
    print("Pop")
    print("R&B/Soul")
    print("Rock")
    print("Quit")


def final_album_selection(subgenre, genre, artist, album, image, link, x, y):
    screen = turtle.Screen()
    screen.clear()
    buttons.clear()

    your_album_is(subgenre, genre, artist, album)
    screen_setup()
    album_button(artist, album, image, link, x, y)  


def classical_menu():
    print("\n--- CLASSICAL MUSIC MENU ---")
    print("Symphony")
    print("Opera")
    print("Sonata")
    print("Chamber")
    print("Cantata")
    print("Ballet")
    print("Concerto")
    print("Suite")


def choice_classical_menu(choice_classical):
    if choice_classical == "symphony":
        print("You selected Symphony Classical music.")
        artist = "Ludwig Van Beethoven"
        album = "Beethoven: Symphonies Nos. 5 & 7"
        image = "classic images/beethoven.gif"
        link = "https://open.spotify.com/album/2rFE6csJ54y18Y25HbQ7xA?si=VaQCx4hgSVastYlJkPUeig"
    elif choice_classical == "opera":
        print("You selected Opera Classical music.")
        artist = "Wolfgang Amadeus Mozart"
        album = "Mozart: Le Nozze di Figaro"
        image = "classic images/mozart.gif"
        link = "https://open.spotify.com/album/2WilpRXuSNXZBptGaPRl2u?si=M-lrPXg1S2uc-T9VUyhFPQ"
    elif choice_classical == "sonata":
        print("You selected Sonata Classical music.")
        artist = "Franz Schubert"
        album = "Schubert: The Last 3 Piano Sonatas"
        image = "classic images/schubert.gif"
        link = "https://open.spotify.com/album/3hAjziZzUeX7NOamoBLVNA?si=2xiHv8UaTDSZ94Ihsn2uRg"
    elif choice_classical == "chamber":
        print("You selected Chamber Classical music.")
        artist = "Bedrich Smetana"
        album = "Smetana: String Quartets Nos. 1 and 2"
        image = "classic images/smentana.gif"
        link = "https://open.spotify.com/album/63bEn6cOGPSHSQs1IXv6De?si=dWjcQJWpRn-sLmzxr5KQiA"
    elif choice_classical == "cantata":
        print("You selected Cantata Classical music.")
        artist = "La Petite Bande and Sigiswald Kuijken"
        album = "Kantaten Im Januar"
        image = "classic images/sigiswald.gif"
        link = "https://open.spotify.com/album/1aOCFHcV83jNSKHPGoDiwl?si=XMbYVAncRQWqOSMWEYSxwQ"
    elif choice_classical == "ballet":
        print("You selected Ballet Classical music.")
        artist = "Pyotr Ilyich Tchaikovsky"
        album = "Tchaikovsky: Ballet Suites"
        image = "classic images/mozart.gif"
        link = "https://open.spotify.com/album/1GD9N0H9CBybYFLvFwoQQT?si=CX4clBSpRfy042f6Tqn8Dg"
    elif choice_classical == "concerto":
        print("You selected Concerto Classical music.")
        artist = "Sergei Rachmaninoff"
        album = "Rachmaninoff: Piano Concertos Nos. 2 & 3"
        image = "classic images/rachmaninoff.gif"
        link = "https://open.spotify.com/album/2tBmH54Yhnnm2L2a7YSIPX?si=JtNv-eBjS6euUttw9ppqTA"
    elif choice_classical == "suite":
        print("You selected Suite Classical music.")
        artist = "Johann Sebastian Bach"
        album = "J.S. Bach: Complete Orchestral Works, Vol. 7"
        image = "classic images/bach.gif"
        link = "https://open.spotify.com/album/4V7ghQeAbfELsVjCo0UI1x?si=669feb217a894a49"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_classical, "classical", artist, album, image, link, 0, 0)


def country_menu():
    print("\n--- COUNTRY MUSIC MENU ---")
    print("Bluegrass")
    print("Honky-Tonk")
    print("Outlaw")
    print("Rock")
    print("Neo-Traditional")
    print("Pop")
    print("Alternative")
    print("Red Dirt")
    print("Texas")


def choice_country_menu(choice_country):
    if choice_country == "bluegrass":
        print("You selected Bluegrass Country music.")
        artist = "Jimmy Martin & The Sunny Mountain Boys"
        album = "Sunny Mountain Anthology"
        image = "country_good/sunny_mtn.gif"
        link = "https://open.spotify.com/album/7AbZ5PUCAwXtemPqh2AhyI?si=QxlOCMh1SoqDLg8oqU1LzA"
    elif choice_country == "honky-tonk":
        print("You selected Honky-Tonk Country music.")
        artist = "Buck Owens and The Buckaroos"
        album = "I've Got a Tiger by the Tail"
        image = "country_good/tiger.gif"
        link = "https://open.spotify.com/album/7DXEdYGHmTaogSfQOGzOlL?si=06KAXNR4R1G9ZcTnvBF5AA"
    elif choice_country == "outlaw":
        print("You selected Outlaw Country music.")
        artist = "Willie Nelson"
        album = "Red Headed Stranger"
        image = "country_good/red_head.gif"
        link = "https://open.spotify.com/album/5aEtg4dxdBk4pj6SJ3hNsM?si=i0ZXTpfoRrSHLYRTLzKjyA"
    elif choice_country == "rock":
        print("You selected Rock Country music.")
        artist = "Bob Dylan"
        album = "John Wesley Harding"
        image = "country_good/john.gif"
        link = "https://open.spotify.com/album/2KzCDxKpgLqBffHu1IZ7Kn?si=f0dc6b9b0dd345b8"
    elif choice_country == "neo-traditional":
        print("You selected Neo-Traditional Country music.")
        artist = "Tyler Childers"
        album = "Country Squire"
        image = "country_good/squire.gif"
        link = "https://open.spotify.com/album/2T9P5dSm786uuxA5tkI1Xb?si=3hMGii0sSB6x_Zj-L9ybob"
    elif choice_country == "pop":
        print("You selected Pop Country music.")
        artist = "The Chicks"
        album = "Fly"
        image = "country_good/fly.gif"
        link = "https://open.spotify.com/album/3y6G5El2I6QrJA9BdfAbqA?si=Y1yOxS7WQmSfVzSZxs2NfA"
    elif choice_country == "alternative":
        print("You selected Alternative Country music.")
        artist = "Lucero"
        album = "Tennessee"
        image = "country_good/tennessee.gif"
        link = "https://open.spotify.com/album/7pNGqfOAI7z0PrwJrdjh1A?si=u2OsyvqNQD6G3SZ70We3FQ"
    elif choice_country == "red dirt":
        print("You selected Red Dirt Country music.")
        artist = "Turnpike Troubadours"
        album = "Diamonds & Gasoline"
        image = "country_good/diamonds.gif"
        link = "https://open.spotify.com/album/5I249HRmXIxJw3IQDUOP5p?si=a0d74e7ef2834107"
    elif choice_country == "texas":
        print("You selected Texas Country music.")
        artist = "Shaver"
        album = "Tramp on Your Street"
        image = "country_good/street.gif"
        link = "https://open.spotify.com/album/4VZK4PLoIdugyfsg3ZHon0?si=OXfIEdSOT6Wv3K5FxUK0RA"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_country, "country", artist, album, image, link, 0, 0)


def electronic_menu():
    print("\n--- ELECTRONIC MUSIC MENU ---")
    print("EDM")
    print("House")
    print("Techno")
    print("Trance")
    print("Drum and Bass")
    print("Dubstep")
    print("Ambient")
    print("Dance")


def choice_electronic_menu(choice_electronic):
    if choice_electronic == "edm":
        print("You selected EDM Electronic music.")
        artist = "The Chemical Brothers"
        album = "Dig Your Own Hole"
        image = "electric images/dig_your_own_hole.gif"
        link = "https://open.spotify.com/album/0FjHy5dCyVROqDUl6f2VTK?si=vh2j2wHtTlqUPwV7sRcwiQ"
    elif choice_electronic == "house":
        print("You selected House Electronic music.")
        artist = "Ninajirachi"
        album = "I Love My Computer"
        image = "electric images/love_my_computer.gif"
        link = "https://open.spotify.com/album/77CZUF57sYqgtznUe3OikQ?si=bkPCGMYRQrWbDLEAjW-l7w"
    elif choice_electronic == "techno":
        print("You selected Techno Electronic music.")
        artist = "B12"
        album = "Time Tourist"
        image = "electric images/time_tourist.gif"
        link = "https://open.spotify.com/album/1EPv9Wogb9LXeot9F34pv4?si=XsXHt4exQ4a-aKyh79FMig"
    elif choice_electronic == "trance":
        print("You selected Trance Electronic music.")
        artist = "Paul Oakenfold"
        album = "Tranceport"
        image = "electric images/tranceport.gif"
        link = "https://open.spotify.com/album/7g1v4x4jbR99UfH7FF3frZ?si=XYRbu8rYSq6jpe2VOo-YDA"
    elif choice_electronic == "dubstep":
        print("You selected Dubstep Electronic music.")
        artist = "Magnetic Man"
        album = "Magnetic Man"
        image = "electric images/magnetic_man.gif"
        link = "https://open.spotify.com/album/1xlyG4VH7qEx1tNVXDtcmr?si=WMeuEoJ0Rh-5_paBmeAfig"
    elif choice_electronic == "drum and bass":
        print("You selected Drum and Bass Electronic music.")
        artist = "Goldie"
        album = "Timeless"
        image = "electric images/timeless.gif"
        link = "https://open.spotify.com/album/67HPieOqDZ6G7WOM09Egbk?si=I_XDTrErS22EwVEGSDznuA"
    elif choice_electronic == "ambient":
        print("You selected Ambient Electronic music.")
        artist = "Brian Eno and Cluster"
        album = "Cluster and Eno"
        image = "electric images/cluster_eno.gif"
        link = "https://open.spotify.com/album/0VSmGsL1RtyjE7bdAaSAvy?si=8yvZZci9QpGldAVrs2iugw"
    elif choice_electronic == "dance":
        print("You selected Dance Electronic music.")
        artist = "LCD Soundsystem"
        album = "This Is Happening"
        image = "electric images/happening.gif"
        link = "https://open.spotify.com/album/4hnqM0JK4CM1phwfq1Ldyz?si=cpBrQ0ObQu2WgnUISKlM_Q"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_electronic, "electronic", artist, album, image, link, 0, 0)


def folk_menu():
    print("\n--- FOLK MUSIC MENU ---")
    print("Traditional")
    print("Bluegrass")
    print("Rock")
    print("Indie")


def choice_folk_menu(choice_folk):
    if choice_folk == "traditional":
        print("You selected Traditional Folk music.")
        artist = "Bob Dylan"
        album = "Bringing It All Back Home"
        image = "folk images/all_back_home.gif"
        link = "https://open.spotify.com/album/1lPoRKSgZHQAYXxzBsOQ7v?si=gEJFamYASLq_RDtZJlZcNg"
    elif choice_folk == "bluegrass":
        print("You selected Bluegrass Folk music.")
        artist = "Blue Highway"
        album = "It's a Long, Long Road"
        image = "folk images/long_road.gif"
        link = "https://open.spotify.com/album/5Xc64l4jp4WoP1RceytCyC?si=e_BQLY7WSBuGIzoDAqvaPg"
    elif choice_folk == "rock":
        print("You selected Rock Folk music.")
        artist = "Big Thief"
        album = "Dragon New Warm Mountain I Believe in You"
        image = "folk images/dragon_mtn.gif"
        link = "https://open.spotify.com/album/7Ln81p86r5cCsesd3KBWIY?si=Qb5kaxbYTEW6oO6Q0u5MTQ"
    elif choice_folk == "indie":
        print("You selected Indie Folk music.")
        artist = "Fleet Foxes"
        album = "Helplessness Blues"
        image = "folk images/helplessness.gif"
        link = "https://open.spotify.com/album/7D0rCfJjFj9x0bdgRKtvzb?si=nj8-_Ux3RXysoTbb08xH-Q"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_folk, "folk", artist, album, image, link, 0, 0)


def hip_hop_rap_menu():
    print("\n--- HIP-HOP/RAP MUSIC MENU ---")
    print("Backpack")
    print("Boom Bap")
    print("Cloud")
    print("Conscious")
    print("Crunk")
    print("Emo")
    print("Gangster")


def choice_hip_hop_rap_menu(choice_hip_hop_rap):
    if choice_hip_hop_rap == "backpack":
        print("You selected Backpack Hip-Hop/Rap music.")
        artist = "Yasiin Bey"
        album = "Black on Both Sides"
        image = "hip hop & rap images/black_on_both_sides.gif"
        link = "https://open.spotify.com/album/5gK2l2LgWY0BA4p9uy27z6?si=7Xpi0WdzSMmcMaF_Dz71Wg"
    elif choice_hip_hop_rap == "boom bap":
        print("You selected Boom Bap Hip-Hop/Rap music.")
        artist = "Gang Starr"
        album = "Step in the Arena"
        image = "hip hop & rap images/step_in_the_arena.gif"
        link = "https://open.spotify.com/album/05wcY4zcfSawCyoutTTxda?si=39088426f4ac4973"
    elif choice_hip_hop_rap == "cloud":
        print("You selected Cloud Hip-Hop/Rap music.")
        artist = "Main Attraktionz"
        album = "808s & Dark Grapes II"
        image = "hip hop & rap images/808s_and_dark_grapes.gif"
        link = "https://open.spotify.com/album/6WbZOX5XuxXX1sUKowCVun?si=AHtQZTZXSnGR6Jzy8x_mdg"
    elif choice_hip_hop_rap == "conscious":
        print("You selected Conscious Hip-Hop/Rap music.")
        artist = "Public Enemy"
        album = "It Takes a Nation of Millions to Hold Us Back"
        image = "hip hop & rap images/nation_of_millions.gif"
        link = "https://open.spotify.com/album/3PxXiYU3PjymOEE22PewGZ?si=a-mvq7PYQWCLmwnYcYKVsw"
    elif choice_hip_hop_rap == "crunk":
        print("You selected Crunk Hip-Hop/Rap music.")
        artist = "Lil Jon and The East Side Boyz"
        album = "Kings of Crunk"
        image = "hip hop & rap images/kings_of_crunk.gif"
        link = "https://open.spotify.com/album/4htcOW08TqINNLbcSf9esI?si=ZSmxLuooT2GBFJdbzAraxg"
    elif choice_hip_hop_rap == "emo":
        print("You selected Emo Hip-Hop/Rap music.")
        artist = "Lil Peep"
        album = "Come Over When You're Sober"
        image = "hip hop & rap images/when_your_sober.gif"
        link = "https://open.spotify.com/album/52JymrguPgkmmwLaWIusst?si=77roCvEoRtWvmOue6_8rlQ"
    elif choice_hip_hop_rap == "gangster":
        print("You selected Gangster Hip-Hop/Rap music.")
        artist = "N.W.A"
        album = "Straight Outta Compton"
        image = "hip hop & rap images/outta_compton.gif"
        link = "https://open.spotify.com/album/0Y7qkJVZ06tS2GUCDptzyW?si=Oe5Av4uwQ_OlZRZcc_Q64g"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_hip_hop_rap, "hip-hop/rap", artist, album, image, link, 0, 0)


def holiday_menu():
    print("\n--- HOLIDAY MUSIC MENU ---")
    print("Halloween")
    print("Christmas")
    print("Thanksgiving")


def choice_holiday_menu(choice_holiday):
    if choice_holiday == "halloween":
        print("You selected Halloween Holiday music.")
        artist = "Various Artists"
        album = "Monster Bop"
        image = "holiday images/monster.gif"
        link = "https://open.spotify.com/album/3XeLByEhc4nFc5ywIUzPiY?si=Dtgf-uY-Q8qREnIg38tgBA"
    elif choice_holiday == "christmas":
        print("You selected Christmas Holiday music.")
        artist = "Vince Guaraldi Trio"
        album = "A Charlie Brown Christmas"
        image = "holiday images/charlie.gif"
        link = "https://open.spotify.com/album/2XnNY3GEkbWHor5kyvXLu4?si=JKe_AeqqTS6BrpkkvkXs-Q"
    elif choice_holiday == "thanksgiving":
        print("You selected Thanksgiving Holiday music.")
        artist = "Neil Young"
        album = "Harvest"
        image = "holiday images/harvest.gif"
        link = "https://open.spotify.com/album/2l3QxNo4QubBNmVKxLeum0"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_holiday, "holiday", artist, album, image, link, 0, 0)


def jazz_menu():
    print("\n--- JAZZ MUSIC MENU ---")
    print("Ragtime")
    print("Dixieland")
    print("Big Band")
    print("Swing")
    print("Bebop")
    print("Cool")
    print("Mainstream")
    print("Blues")
    print("Ska")
    print("Smooth")


def choice_jazz_menu(choice_jazz):
    if choice_jazz == "ragtime":
        print("You selected Ragtime Jazz music.")
        artist = "Peacherine Ragtime Society Orchestra"
        album = "Take Me to the Ragtime Dance"
        image = "jazz images/ragtime_dance.gif"
        link = "https://open.spotify.com/album/3T0KCupgJG5EPKZO01cou7?si=ZKjgPILcTyWr8vj2s0JxYw"
    elif choice_jazz == "dixieland":
        print("You selected Dixieland Jazz music.")
        artist = "Dukes of Dixieland and Louis Armstrong"
        album = "Louie and the Dukes of Dixieland"
        image = "jazz images/dixieland.gif"
        link = "https://open.spotify.com/album/5OJrHl6YHBteVqUjdEQT2u?si=Lp3OMIh0R16jlpeQzmB-vg"
    elif choice_jazz == "big band":
        print("You selected Big Band Jazz music.")
        artist = "Count Basie"
        album = "The Atomic Mr. Basie"
        image = "jazz images/atomic basie.gif"
        link = "https://open.spotify.com/album/10l9GvNgkuRCNstbOgz2mG?si=2UEsxV3vSS2erQWBSaxCEw"
    elif choice_jazz == "swing":
        print("You selected Swing Jazz music.")
        artist = "Duke Ellington"
        album = "Never No Lament: The Blanton-Webster Band"
        image = "jazz images/never_no_lament.gif"
        link = "https://open.spotify.com/album/2gVe4gvBXKlCLDeS3BaUfL?si=p-dqvHgZQxqy55UIwuxq0g"
    elif choice_jazz == "bebop":
        print("You selected Bebop Jazz music.")
        artist = "Clifford Brown and Max Roach"
        album = "Study in Brown"
        image = "jazz images/in_brown.gif"
        link = "https://open.spotify.com/album/3158RZskTkHMhPvQICUeQ1?si=1XcVfcCpQmyhKK1Woh_TLw"
    elif choice_jazz == "cool":
        print("You selected Cool Jazz music.")
        artist = "Bill Evans Trio"
        album = "Waltz for Debby"
        image = "jazz images/debby.gif"
        link = "https://open.spotify.com/album/0MjlKhtsyax9HSWNkYaWM2?si=SJs4NUTdSNW0Q2Hj1A0Bfw"
    elif choice_jazz == "mainstream":
        print("You selected Mainstream Jazz music.")
        artist = "Oscar Peterson"
        album = "Exclusively for My Friends"
        image = "jazz images/for_my_friends.gif"
        link = "https://open.spotify.com/album/6Wf9IXPqc94JTtiPZ3WmnQ?si=yBRZyvVqQCSY0PPeyB588Q"
    elif choice_jazz == "blues":
        print("You selected Blues Jazz music.")
        artist = "Robben Ford"
        album = "A Day in Nashville"
        image = "jazz images/nashville.gif"
        link = "https://open.spotify.com/album/5bBne1qkEvw0V9t7ROSZbR?si=WcRcuhEdTi68mr_vFEHv-g"
    elif choice_jazz == "ska":
        print("You selected Ska Jazz music.")
        artist = "The Skatalites"
        album = "Hi-Bop Ska"
        image = "jazz images/hi_bop.gif"
        link = "https://open.spotify.com/album/5v5gIWwLsq7V0j3HZ9haWK?si=tR9TidNPQ1u6CIzKvuDGfg"
    elif choice_jazz == "smooth":
        print("You selected Smooth Jazz music.")
        artist = "Grover Washington Jr."
        album = "Winelight"
        image = "jazz images/winelight.gif"
        link = "https://open.spotify.com/album/50gtvo0hufJj06ipbOjAiU?si=Y1yOxS7WQmSfVzSZxs2NfA"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_jazz, "jazz", artist, album, image, link, 0, 0)


def pop_music_menu():
    print("\n--- POP MUSIC MENU ---")
    print("Classic")
    print("City")
    print("House")
    print("Indie")
    print("Rock")
    print("Teen")
    

def choice_pop_menu(choice_pop):
    genre = "pop"
    if choice_pop == "classic":
        artist = "Michael Jackson"
        album = "Thriller"
        image = "pop images/mj_thriller_final.gif"
        link = "https://open.spotify.com/album/2ANVost0y2y52ema1E9xAZ?si=3stIW4l-RV6TC7rf-Jkdkg"
    elif choice_pop == "city":
        artist = "Miki Matsubara"
        album = "Pocket Park"
        image = "pop images/pocket_park_final.gif"
        link = "https://open.spotify.com/album/48I17j8JwxGEe2FQAiQ75P?si=wOkoiHh-Ss-MyrQrLkGpgQ"
    elif choice_pop == "house":
        artist = "Daft Punk"
        album = "Discovery"
        image = "pop images/discovery_final.gif"
        link = "https://open.spotify.com/album/2noRn2Aes5aoNVsU6iWThc?si=_g3_TGE8Q-29O5fblbcjOQ"        
    elif choice_pop == "indie":
        artist = "Rio Romeo"
        album = "Good Grief!"
        image = "pop images/good_grief_final.gif"
        link = "https://open.spotify.com/album/16MOkD1vWiHfWBTbkkMbBU?si=7R0BAEXXQpeQy4U4MC_FsQ"        
    elif choice_pop == "rock":
        artist = "No Doubt"
        album = "Tragic Kingdom"
        image = "pop images/no_doubt_final.gif"
        link = "https://open.spotify.com/album/3VekjWskUut57hx6W9wqL8?si=-dGDrhMNQTa91MZrX9WZ6w"      
    elif choice_pop == "teen":
        artist = "Britney Spears"
        album = "...Baby One More Time"
        image = "pop images/baby_one_more_time_final.gif"
        link = "https://open.spotify.com/album/3WNxdumkSMGMJRhEgK80qx?si=KFxW0af-QKOosSdj1L2XNA"        
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_pop, genre, artist, album, image, link, 0, 0)


def rb_soul_menu():
    print("\n--- R&B/SOUL MUSIC MENU ---")
    print("Classic")
    print("Contemporary")
    print("Neo-Soul")
    print("Alternative")
    print("Quiet Storm")
    print("Trap")


def choice_rb_soul_menu(choice_rb_soul):
    if choice_rb_soul == "classic":
        artist = "Lauryn Hill"
        album = "The Miseducation of Lauryn Hill"
        image = "r & b soul images/lauryn_hill.gif"
        link = "https://open.spotify.com/album/1BZoqf8Zje5nGdwZhOjAtD?si=950f8b9fb03446b8"
    elif choice_rb_soul == "contemporary":
        artist = "D'Angelo"
        album = "Black Messiah"
        image = "r & b soul images/black_messiah.gif"
        link = "https://open.spotify.com/album/5Hfbag0SsHxafx1SySFSX6?si=qn9Vg-jiR1OISjDocMOBXA"
    elif choice_rb_soul == "neo-soul":
        artist = "Erykah Badu"
        album = "Baduizm"
        image = "r & b soul images/baduizm.gif"
        link = "https://open.spotify.com/album/3qr4pTBWEU1SVf01j6RAx3?si=ARAcHjuJTGuhKTdOfqn-Vw"
    elif choice_rb_soul == "alternative":
        artist = "Frank Ocean"
        album = "Channel Orange"
        image = "r & b soul images/orange.gif"
        link = "https://open.spotify.com/album/392p3shh2jkxUxY2VHvlH8?si=93e410eda1d54636"
    elif choice_rb_soul == "quiet storm":
        artist = "Smokey Robinson"
        album = "A Quiet Storm"
        image = "r & b soul images/quiet_storm.gif"
        link = "https://open.spotify.com/album/7LRGv7pDjDJtqhThkocBXZ?si=d9c75026f45a40e1"
    elif choice_rb_soul == "trap":
        artist = "Anderson .Paak"
        album = "Malibu"
        image = "r & b soul images/malibu.gif"
        link = "https://open.spotify.com/album/4VFG1DOuTeDMBjBLZT7hCK?si=FKN_5j6kTCeeh_SDJSzXOQ"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_rb_soul, "r&b/soul", artist, album, image, link, 0, 0)


def rock_music_menu():
    print("\n--- ROCK MUSIC MENU ---")  
    print("Classic")
    print("Pop")
    print("Soft")
    print("Folk")
    print("Hard")
    print("Blues")
    print("Punk")
    print("Goth")
    print("Indie")
    print("Grunge")


def choice_rock_menu(choice_rock):
    if choice_rock == "classic":
        artist = "Lynyrd Skynyrd"
        album = "Pronounced 'Lĕh-'nérd 'Skin-'nérd"
        image = "rock images/skynyrd.gif"
        link = "https://open.spotify.com/album/6DExt1eX4lflLacVjHHbOs?si=8942301abcb9420f"
    elif choice_rock == "pop":
        artist = "The Beatles"
        album = "Revolver"
        image = "rock images/revolver.gif"
        link = "https://open.spotify.com/album/3PRoXYsngSwjEQWR5PsHWR?si=41445073d51a4d1c"
    elif choice_rock == "soft":
        artist = "CMAT"
        album = "Euro-Country"
        image = "rock images/euro.gif"
        link = "https://open.spotify.com/album/6p8GFQi9D44s9ODeml47ag?si=1e9cc87b2b6b44f0"
    elif choice_rock == "folk":
        artist = "Simon & Garfunkel"
        album = "Sounds of Silence"
        image = "rock images/sounds.gif"
        link = "https://open.spotify.com/album/07RAGILF28QweYQSZasr5k?si=eac65a37a6a04d75"
    elif choice_rock == "hard":
        artist = "Led Zeppelin"
        album = "Led Zeppelin IV"
        image = "rock images/led_zeppelin.gif"
        link = "https://open.spotify.com/album/5EyIDBAqhnlkAHqvPRwdbX?si=138987a286624a13"
    elif choice_rock == "blues":
        artist = "The Black Keys"
        album = "Rubber Factory"
        image = "rock images/rubber.gif"
        link = "https://open.spotify.com/album/1rlGDm1KQJfDyT5v1U8Xk5?si=668bd027624d49fa"
    elif choice_rock == "punk":
        artist = "Ramones"
        album = "Ramones"
        image = "rock images/ramones.gif"
        link = "https://open.spotify.com/album/5uYDAwW0SZgcfOFkxrST64?si=9d68640950a94aec"
    elif choice_rock == "goth":
        artist = "The Cure"
        album = "Disintegration"
        image = "rock images/cure.gif"
        link = "https://open.spotify.com/album/6vQB3ZBxnQPP3jQcGV2qzg?si=f5fd575f35a740ce"
    elif choice_rock == "indie":
        artist = "Black Box Recorder"
        album = "The Facts of Life"
        image = "rock images/facts_of_life.gif"
        link = "https://open.spotify.com/album/1h4uKWSEO2sVWpVrofyk85?si=4daa4e5041b743c5"
    elif choice_rock == "grunge":
        artist = "The Presidents of the United States of America"
        album = "The Presidents of the United States of America (31st Anniversary Deluxe Album)"
        image = "rock images/USA.gif"
        link = "https://open.spotify.com/album/2ZnnEtpH0VhUT94M5zTsPu?si=5c139dccdf1f49d7"
    else:
        print("Invalid selection. Please try again.")
        return

    final_album_selection(choice_rock, "rock", artist, album, image, link, 0, 0)


def main():
    introduction()
    while True:
        show_menu()
        choice = input("Please type your choice:  ").lower()
        if choice == "classical":
            classical_menu()
            choice_classical = input("Please type your choice:  ").lower()
            choice_classical_menu(choice_classical)
        elif choice == "country":
            country_menu()
            choice_country = input("Please type your choice:  ").lower()
            choice_country_menu(choice_country)
        elif choice == "electronic":
            electronic_menu()
            choice_electronic = input("Please type your choice:  ").lower()
            choice_electronic_menu(choice_electronic)
        elif choice == "folk":
            folk_menu()
            choice_folk = input("Please type your choice:  ").lower()
            choice_folk_menu(choice_folk)
        elif choice == "hip-hop/rap" or choice == "hip-hop" or choice == "rap":
            hip_hop_rap_menu()
            choice_hip_hop_rap = input("Please type your choice:  ").lower()
            choice_hip_hop_rap_menu(choice_hip_hop_rap)
        elif choice == "holiday":
            holiday_menu()
            choice_holiday = input("Please type your choice:  ").lower()
            choice_holiday_menu(choice_holiday)
        elif choice == "jazz":
            jazz_menu()
            choice_jazz = input("Please type your choice:  ").lower()
            choice_jazz_menu(choice_jazz)
        elif choice == "pop":
            pop_music_menu()
            choice_pop = input("Please type your choice:  ").lower()
            choice_pop_menu(choice_pop)
        elif choice == "r&b/soul" or choice == "r&b" or choice == "r and b" or choice == "soul":
            rb_soul_menu()
            choice_rb_soul = input("Please type your choice:  ").lower()
            choice_rb_soul_menu(choice_rb_soul)
        elif choice == "rock":
            rock_music_menu()
            choice_rock = input("Please type your choice:  ").lower()
            choice_rock_menu(choice_rock)
        elif choice == "quit":
            print("Thank you for using the Music Album Selection Program. Goodbye!")
        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()