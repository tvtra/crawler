import requests
import json
from datetime import datetime
from time import sleep

cookies = {
    'datr': '7zvLaT2nmRV2FW4H1jzANT5k',
    'sb': '7zvLaekGvP06ca9YehHWZTax',
    'locale': 'vi_VN',
    'c_user': '61576467996340',
    'dpr': '1.25',
    'xs': '16%3ACo7dEKKH0qLa3A%3A2%3A1774926886%3A-1%3A-1%3A%3AAcxgJzwNoYPKC8vCbU0VKcHzyBHgEd9i__zd6MHEo8U',
    'wd': '807x953',
    'fr': '1WNmQdbvaWkCVS5ah.AWe2P5u8T4_Oi-2GLJ9PAkeYuYgLyEmnH5p2urjcCTam5hQRemw.Bpzwsq..AAA.0.0.BpzxEr.AWeppw1bULi_0lPaI8Hw2F146I0',
    'ps_l': '1',
    'ps_n': '1',
    'presence': 'C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1775178038241%2C%22v%22%3A1%7D',
}

headers = {
    'accept': '*/*',
    'accept-language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://www.facebook.com',
    'priority': 'u=1, i',
    'referer': 'https://www.facebook.com/',
    'sec-ch-prefers-color-scheme': 'light',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-full-version-list': '"Chromium";v="146.0.7680.165", "Not-A.Brand";v="24.0.0.0", "Google Chrome";v="146.0.7680.165"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"7.0.0"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'x-asbd-id': '359341',
    'x-fb-friendly-name': 'CometNewsFeedPaginationQuery',
    'x-fb-lsd': '8QeCGB6jP2J9wBEt3JoKVk',
    # 'cookie': 'datr=7zvLaT2nmRV2FW4H1jzANT5k; sb=7zvLaekGvP06ca9YehHWZTax; locale=vi_VN; c_user=61576467996340; dpr=1.25; xs=16%3ACo7dEKKH0qLa3A%3A2%3A1774926886%3A-1%3A-1%3A%3AAcxgJzwNoYPKC8vCbU0VKcHzyBHgEd9i__zd6MHEo8U; wd=807x953; fr=1WNmQdbvaWkCVS5ah.AWe2P5u8T4_Oi-2GLJ9PAkeYuYgLyEmnH5p2urjcCTam5hQRemw.Bpzwsq..AAA.0.0.BpzxEr.AWeppw1bULi_0lPaI8Hw2F146I0; ps_l=1; ps_n=1; presence=C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1775178038241%2C%22v%22%3A1%7D',
}

data = {
    'av': '61576467996340',
    '__aaid': '0',
    '__user': '61576467996340',
    '__a': '1',
    '__req': '1m',
    '__hs': '20546.HCSV2:comet_pkg.2.1...0',
    'dpr': '1',
    '__ccg': 'EXCELLENT',
    '__rev': '1036556211',
    '__s': '00mp06:3owgr7:5ejrhs',
    '__hsi': '7624331572589176232',
    '__dyn': '7xeUjGU5a5Q1ryaxG4Vp41twWwIxu13wFwhUKbgS3q2ibwNw9G2Saw8i2S1DwUx60GE5O0BU2_CxS320qa321Rwwwqo462mcwfG12wOx62G5Usw9m1YwBgK7o6C1uwoE4G17yovwRwlE-U2exi4UaEW2G1jwUBwJK14xm3y3aexfxmu3W3rwxwjFovUaU6a0BEbUG2-azqwt8eo88cA0Lo4q58jyUaUbGxe6Uak0zU8oC1hxB0jUpwgUjz89oeE-5oabDzUiBG2OUqwjVqwLwlE7m11zU520XEaUcEK6Eqwby0QUqw',
    '__csr': 'g9s6In97hIdNYnf7EBOhJ88n4R5Onb4WFiFYoy9iEyfZjGBTqdaBtkytFklGGQKYBdrHj_ttOjWqKjJV49VmFpqGGpp5JavDiVeVQ8jSU-qKqQbIxmEFeAVWijyVoCbnGV9aG9HK4UyjDUyXHDLAGbxWt4gGmez4G-qmqmjGGiBUDCwzqyoPxmqWgmx2iFEhzoW6oCayqAxCi6oW6GnQdUWdxaaCKu9BxW14Bx-22ul4gao-7FqzFUoG5-dxa12wKAxe9x6irz48xCmF98GbyoWmFo98-8xedxmEowmF89-fyErVVEkU-3C1dz888nwHzoswHwCCy8coG9CAwzwhe4oS1tgcpUeU5W3eu8zotwHxuuE8E88W26bAK0ga0Jo2ig5Gu0AU6maw4Pw-ghwmU8o1JEG0lS0aZwio5m0gu0LU0z617wjE7e2-0C9eZ0i8vgJeax_w9m0zV8kxm0xE2RwVw5wBg1io1mE8o1xUrVo4-02Jq0k206d80orw8zw4JofU3sw0fjQMnwetweW2u0jR0YCo0A6qm0Ro32gd60zE0wG02_u0cvw9e0c6w4Lyo0uiyE0wC4U2aw3hoB38x00Itw0G-l0Tg0GW0EUnc0Y80Y60uWcg0iVw2-U3pweq0-o70Ey0DU8808oUC0hG0HJ0',
    '__hsdp': 'g4ywjphG4EN4zaxy4C8xGmojEgAxa8g9EdFAawjErfEG1OCjh4z88QCWq448AYain112i8EimT12g4FMH17A8yEcmBq4CFeKiPN93gCWcNMEyC6ahOq4jAkj2dXECtGpCkxhb2i18maP2x34Ix8IgXFc4sNI5O7qimwx8Ehrr9coV1sxjEl8R2Z4Gmz4V4Au74O9a4pGwBxydG9oyl0Exabxa9yx6mt33KqWDCafzA44EogeJ4e2O7EtS7Qmyy20XwOCc7EqlmawF86UJ7yUCl2EkxB1e0yGxp38G0CA4EO9K7o4i6UCu18Q4Evh43m2LxO1gzAUlwMw4ZpU3Hw8iUxu7IM2Soow_wOw9yE6VS7o88bo1v8b813E2zwCwe26obEcE9U17o5-m1SwFw5_wj8bU0C-0pi13w8i0YU2rw29K2G5823wXweC0Yoc81nE1oE1EU0Nq0I86C8xO0P82Xw4KK0ji0jm0-E0J63q0ly3y0ue1swMweW360dDwaC1Ax-0g20s60hm2W0g-0C8',
    '__hblp': '0wDig4m5rU2Bo4W3S0Rk2eFo9o5GE9E3IwwyEC7o5KfCBwUwpVUiwJhod985i2y1gwCxS18wJyEhDKqm4HwNwIwABwTwxxHxW6Uf41Sw9CdwCwbd1u0CEjDxa7p85K9DwiUix-l1O9zEaUugsgcoWC5oc838wtoy0z85Px-0C83lCwEzUqxu1TzEhG1KWgtwwwJw5Yy814o34wCwdmaxC48twg8pz86u6Uiwq8gwnVo7q2C0D8c89UeV84y3m5E9U18o2kwc20RU2YwRzo5m6Ejwr8aE5K3u1zwcnK8w5hUaEWm0wU-2K0Wo9U2Oz8C22fwywaW3i1nwaiE2Ww4LwsU5mfwa65U4T-0N8W0PE2Mwqoy786i1Dw9K7U1bHwa-0x8138a83WwdK0yotx-0wU7ybwAwSwbO0CUe81NFoKawn8c86O9wtUco1mo0wS5U5K36U6i7U2ewsoS0b9yU8F88E4u8ws8oz8jCwxzpE4q0FV8881Sk',
    '__sjsp': 'g4ywjphG4EN4zaxy4C8xGmojEgAxa8g9EdFAawjEAhfEG16wECjh4z8N3QCWq448AZ47in2sYA98wlmT12g4FMH17A8yEcmBqHgyAWVbf4Adb6KRjq4yBGr5ahHW9sVq4gz-UrUigpgb8NxdcUc8920SwLBx6lw8q0woozotwFxW0jO0ka1Fw',
    '__comet_req': '15',
    'fb_dtsg': 'NAfvFvB9Jp-cfscEtgG53OqcqqaNFk_fplhrqlPZSrD2hCI6-_b-80A:16:1774926886',
    'jazoest': '25500',
    'lsd': '8QeCGB6jP2J9wBEt3JoKVk',
    '__spin_r': '1036556211',
    '__spin_b': 'trunk',
    '__spin_t': '1775178027',
    '__crn': 'comet.fbweb.CometHomeRoute',
    'fb_api_caller_class': 'RelayModern',
    'fb_api_req_friendly_name': 'CometNewsFeedPaginationQuery',
    'server_timestamps': 'true',
    'variables': '{"RELAY_INCREMENTAL_DELIVERY":true,"clientQueryId":"851db51a-6823-4202-907b-092f2a3b24eb","clientSession":null,"connectionClass":"EXCELLENT","count":5,"cursor":"FRQVAhsBXAIVFBhcTVRjM05URTNPREF5TnpveE56YzFNVGM0TURJM09qRXdPaTAxTnpnNE5qWTBNelk0TXpVeE1qTTROemc0T2pBNkxUY3hNemM1TURFeE9EVTRNRFExT0RFeE1UTTYAGwNVAhIYBBwUFQIA","experimentalValues":null,"feedLocation":"NEWSFEED","feedStyle":"DEFAULT","feedbackSource":1,"focusCommentID":null,"orderby":["TOP_STORIES"],"privacySelectorRenderLocation":"COMET_STREAM","recentVPVs":[{"client_vpv_token":"b6367c35-f25c-4946-a411-b69da4c9f196","evt":"vpv","feed_backend_data_serialized_payloads":"GwlGsgMOGqCRrKrA7/EEbgLwAwKeAaABAOL7vYPEwC38AwK0Aw4i4vu9g8TALRsBSMABCGZvbGxvd2VlGwAA","fetch_tracking":false,"original_qid":"-7137903384622660575","qid":"-7137903384622660575","timestamp":1775178091611,"vsid":"-3714648944135415537","vspos":1},{"client_vpv_token":"c399b181-252c-4640-8201-08ad3aec1534","evt":"vpv","feed_backend_data_serialized_payloads":"GwZGGuKN1fWCx6EFxgGw6gHsATL8AxjCAcoWtAMGGwFIwAEEbm9uZRsDSbbmAwbe5gMGhOcDBgA=","fetch_tracking":false,"original_qid":"-7137903384622660575","qid":"-7137903384622660575","timestamp":1775178091611,"vsid":"-1310209904060593091","vspos":2},{"client_vpv_token":"180e4171-0063-4b9d-88fd-26272efdcc30","evt":"vpv","feed_backend_data_serialized_payloads":"GwtGsgMWGv6W1dKCgacF7AEmbgLwAwKeAaABAOzP1amsvy38AxzCAVy0AxYi7M/Vqay/LRsBSMABA2ZvZhsDSbbmA1aS5JS62cLEAs7F2dX12ZEElOjm34vpygGqk7/r/ueIAtTAr83fid8C3uYDNvCzi/Sa8qwH/LOt8LnxiySQzc/K4vyuA4TnAybws4v0mvKsB/yzrfC58YskAA==","fetch_tracking":false,"original_qid":"-7137903384622660575","qid":"-7137903384622660575","timestamp":1775178097282,"vsid":"9023355358909505952","vspos":3},{"client_vpv_token":"8f269363-f4cc-4c86-8ffe-ee3c2ef81497","evt":"vpv","feed_backend_data_serialized_payloads":"GwtGsgMOGsahuvmP1NBd7AEmbgLwAwKeAaABAKb16szqvC38AxzCAe4DtAMOIqb16szqvC0bAUjAAQNmb2YbA0m25gNWzsXZ1fXZkQSqk7/r/ueIApLklLrZwsQC1MCvzd+J3wKU6Obfi+nKAd7mA1b+jf6wi7LkA/yzrfC58Yskjo+5ia+tiiTMnoLr5N/3AZDNz8ri/K4DhOcDNv6N/rCLsuQD/LOt8LnxiySOj7mJr62KJAA=","fetch_tracking":false,"original_qid":"-7137903384622660575","qid":"-7137903384622660575","timestamp":1775178174005,"vsid":"6430965781480999778","vspos":4},{"client_vpv_token":"b130e964-c99f-444e-8ed7-21ab775b5455","evt":"vpv","feed_backend_data_serialized_payloads":"GwxGsgMGGprvpLqD7LgDxgHgpBPsASZuAvADAp4BoAEAxoHyiPDALfwDHMIBgAK0AwYixoHyiPDALRsBSMABA2ZvZhsDSbbmA1bC/ZP7sYHkCYSSyOin1X78w8uRo/p88M/hl/27rQSg64eeobnBBd7mAzb+jf6wi7LkA/yzrfC58YskkM3PyuL8rgOE5wMm/o3+sIuy5AP8s63wufGLJAA=","fetch_tracking":false,"original_qid":"-7137903384622660575","qid":"-7137903384622660575","timestamp":1775178176291,"vsid":"-5119630005620355580","vspos":5},{"client_vpv_token":"4c47ec2a-f8f8-4d4c-9f1a-863c564302cd","evt":"vpv","feed_backend_data_serialized_payloads":"GwpGsgMOGtbEyYGzl88GbgLwAwKeAaABAJSk3qOZvi38AwLCAe4DtAMOIpSk3qOZvi0bAUjAAQhmb2xsb3dlZRsDSbbmA1aS5JS62cLEAs7F2dX12ZEElOjm34vpygGqk7/r/ueIAtTAr83fid8C3uYDBoTnAwYA","fetch_tracking":false,"original_qid":"-7137903384622660575","qid":"-7137901185804581113","timestamp":1775178178092,"vsid":"4606245775872059050","vspos":6}],"referringStoryRenderLocation":null,"refreshMode":"COLD_START","renderLocation":"homepage_stream","scale":1,"shouldChangeBRSLabelFieldName":true,"shouldObfuscateCategoryField":true,"shouldUseBRSLabelFieldNameV1":true,"shouldUseBRSLabelFieldNameV2":false,"useDefaultActor":false,"__relay_internal__pv__GHLShouldChangeSponsoredAuctionDistanceFieldNamerelayprovider":false,"__relay_internal__pv__GHLShouldUseSponsoredAuctionLabelFieldNameV1relayprovider":false,"__relay_internal__pv__GHLShouldUseSponsoredAuctionLabelFieldNameV2relayprovider":false,"__relay_internal__pv__GHLShouldChangeSponsoredDataFieldNamerelayprovider":true,"__relay_internal__pv__GHLShouldChangeAdIdFieldNamerelayprovider":true,"__relay_internal__pv__CometFeedStory_enable_post_permalink_white_space_clickrelayprovider":false,"__relay_internal__pv__CometUFICommentActionLinksRewriteEnabledrelayprovider":false,"__relay_internal__pv__CometUFICommentAvatarStickerAnimatedImagerelayprovider":false,"__relay_internal__pv__IsWorkUserrelayprovider":false,"__relay_internal__pv__TestPilotShouldIncludeDemoAdUseCaserelayprovider":false,"__relay_internal__pv__FBReels_deprecate_short_form_video_context_gkrelayprovider":true,"__relay_internal__pv__FBReels_enable_view_dubbed_audio_type_gkrelayprovider":true,"__relay_internal__pv__CometImmersivePhotoCanUserDisable3DMotionrelayprovider":false,"__relay_internal__pv__WorkCometIsEmployeeGKProviderrelayprovider":false,"__relay_internal__pv__IsMergQAPollsrelayprovider":false,"__relay_internal__pv__FBReelsMediaFooter_comet_enable_reels_ads_gkrelayprovider":true,"__relay_internal__pv__CometUFIReactionsEnableShortNamerelayprovider":false,"__relay_internal__pv__CometUFICommentAutoTranslationTyperelayprovider":"ORIGINAL","__relay_internal__pv__CometUFIShareActionMigrationrelayprovider":true,"__relay_internal__pv__CometUFISingleLineUFIrelayprovider":true,"__relay_internal__pv__CometUFI_dedicated_comment_routable_dialog_gkrelayprovider":true,"__relay_internal__pv__FBReelsIFUTileContent_reelsIFUPlayOnHoverrelayprovider":true,"__relay_internal__pv__GroupsCometGYSJFeedItemHeightrelayprovider":206,"__relay_internal__pv__ShouldEnableBakedInTextStoriesrelayprovider":false,"__relay_internal__pv__StoriesShouldIncludeFbNotesrelayprovider":true}',
    'doc_id': '35252217291030039',
}


while True:
    response = requests.post('https://www.facebook.com/api/graphql/', cookies=cookies, headers=headers, data=data)
    # print(response.text)

    raw = response.text.replace("for (;;);", "")

    # lấy dòng JSON đầu tiên
    first_json_line = raw.splitlines()[0]

    data_json = json.loads(first_json_line)

    post = data_json["data"]["viewer"]["news_feed"]["edges"][0]

    results = []
    result = {}
    try:
        
        node = post["node"]

        # 🔹 name + url
        actors = node.get("actors", [])
        name = actors[0].get("name") if actors else None
        url = actors[0].get("url") if actors else None

        result['name'] = name
        result['url'] = url

        # 🔹 text
        try:
            text = node["comet_sections"]["content"]["story"]["comet_sections"]["message"]["story"]["message"]["text"]
        except:
            text = node.get("message", {}).get("text", "")

        result['text'] = text

        # 🔹 time (timestamp → readable)
        timestamp = node["comet_sections"]["timestamp"]["story"]["creation_time"]
        time_str = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S") if timestamp else None
        result['time'] = time_str


        # # 🔹 like + comment
        interaction_count = node["comet_sections"]["feedback"]["story"]["story_ufi_container"]["story"]["feedback_context"]["feedback_target_with_context"]["comet_ufi_summary_and_actions_renderer"]["feedback"]["adaptive_ufi_action_renderers"]
        like_count = interaction_count[0]["feedback"]["reaction_count"]["count"]
        commnent_count = interaction_count[1]["feedback"]["comment_rendering_instance"]["comments"]["total_count"]
        result['like'] = like_count
        result['comment'] = commnent_count
    except Exception as e:
        break

    # Print elements from results array
    print('name: ', result.get('name'))
    print('url: ', result.get('url'))
    print('text: ', result.get('text'))
    print('time: ', result.get('time'))
    print('like: ', result.get('like'))
    print('comment: ', result.get('comment'))
    print('---'*20)

    sleep(5)
