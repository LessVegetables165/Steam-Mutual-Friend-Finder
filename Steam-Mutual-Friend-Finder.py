from requests_html import HTMLSession

def get_friends(link_1,link_2):
    s = HTMLSession()
    links = [link_1,link_2]
    friends = [[],[]]
    links_usernames = []
    i=0
    for link in links:
        r_friend = s.get(link+"/friends/")
        r_username = s.get(link)
        friend_elements = r_friend.html.find("a.selectable_overlay")
        username_elements = r_username.html.find("span.actual_persona_name")
        for friend_element in friend_elements:
            link = str(friend_element)
            href_index = link.index("href") + 6
            end_index = link.index("'>")
            friends[i].append(link[href_index:end_index])
        for username_element in username_elements:
            links_usernames.append(username_element.text)
        i+=1
    friends_1 = friends[0]
    friends_2 = friends[1]
    common_friends = []
    for friend_1 in friends_1:
        for friend_2 in friends_2:
            if friend_1 == friend_2:
                common_friends.append(friend_1)
    print(f"Common friends of {links_usernames[0]} and {links_usernames[2]}")
    for common_friend in common_friends:
        friend_index = common_friends.index(common_friend)
        r_friend_username = s.get(common_friend)
        friend_username = r_friend_username.html.find("span.actual_persona_name",first=True).text
        result = f"{friend_index}) USERNAME:[{friend_username}] LINK:[{common_friend}]"
        print(result)




