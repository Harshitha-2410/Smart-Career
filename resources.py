
music_links = {
    "Software Developer": "https://www.youtube.com/watch?v=9Z4wUKBkD94&pp=ygUIZW5naW5uZXI%3D",
    "Data Scientist": "https://www.youtube.com/watch?v=W03qqj6Enb8&pp=ygUdZGF0YSBzY2llbnRpc3QgcmVsYXRlZCB2aWRlb3M%3D",
    "Artist": "https://www.youtube.com/shorts/DR08M6dgYx0",
    "Teacher":"https://www.youtube.com/watch?v=vrU6YJle6Q4&pp=ygUWVGVhY2hlciByZWxhdGVkIHZpZGVvcw%3D%3D",
    "Nurse":"https://www.youtube.com/shorts/qy8dpVXrmSE",
    "Animator":"https://www.youtube.com/shorts/oE3-bl1yhr4",
    "AI Engineer":"https://www.youtube.com/shorts/R_3tMiBPFD0",
    "Doctor":"https://www.youtube.com/shorts/4JZztUxZ2uM"
}

def get_music_link(mood):
    return music_links.get(mood)
