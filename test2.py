import requests
import json
from datetime import datetime
from time import sleep

cookies = {
    'datr': 'rD_LaYknDcbqDgC2S9qkjCN0',
    'sb': 'rD_LabhhNjyvA85d2Af6ttxB',
    'locale': 'vi_VN',
    'c_user': '61576467996340',
    'ps_l': '1',
    'ps_n': '1',
    'presence': 'C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1775005889576%2C%22v%22%3A1%7D',
    'wd': '913x953',
    'fr': '1zYWJovqtLBZARyc9.AWcOmDzouXAEHKxpDDtRdnbtys62tQoI0BoI9uOkapNEQNnRaxU.BpzHUv..AAA.0.0.BpzHUv.AWcUyQ9kTGCcTYbAOODGQigphjU',
    'xs': '41%3AlZ-ZD2QTYo720Q%3A2%3A1774927985%3A-1%3A-1%3A%3AAcxyQnGk2z_9T9rXN_msPRM3-qOYZRG0Cf0sRCA1o2M',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://www.facebook.com',
    'priority': 'u=1, i',
    'referer': 'https://www.facebook.com/bantronchinhtri',
    'sec-ch-prefers-color-scheme': 'light',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-full-version-list': '"Chromium";v="146.0.7680.165", "Not-A.Brand";v="24.0.0.0", "Google Chrome";v="146.0.7680.165"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"10.0.0"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'x-asbd-id': '359341',
    'x-fb-friendly-name': 'ProfileCometTimelineFeedRefetchQuery',
    'x-fb-lsd': 'XQEt9R0Qsk4bNgg2AWrGOz',
    # 'cookie': 'datr=rD_LaYknDcbqDgC2S9qkjCN0; sb=rD_LabhhNjyvA85d2Af6ttxB; locale=vi_VN; c_user=61576467996340; ps_l=1; ps_n=1; presence=C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1775005889576%2C%22v%22%3A1%7D; wd=913x953; fr=1zYWJovqtLBZARyc9.AWcOmDzouXAEHKxpDDtRdnbtys62tQoI0BoI9uOkapNEQNnRaxU.BpzHUv..AAA.0.0.BpzHUv.AWcUyQ9kTGCcTYbAOODGQigphjU; xs=41%3AlZ-ZD2QTYo720Q%3A2%3A1774927985%3A-1%3A-1%3A%3AAcxyQnGk2z_9T9rXN_msPRM3-qOYZRG0Cf0sRCA1o2M',
}

data = {
    'av': '61576467996340',
    '__aaid': '0',
    '__user': '61576467996340',
    '__a': '1',
    '__req': '40',
    '__hs': '20544.HCSV2:comet_pkg.2.1...0',
    'dpr': '1',
    '__ccg': 'EXCELLENT',
    '__rev': '1036367459',
    '__s': 'ungl0y:46i0uh:wuzu5q',
    '__hsi': '7623589556089265470',
    '__dyn': '7xeUjGU5a5Q1ryaxG4Vp41twWwIxu13wFG14yUJ3odE98K360CEboG0x8bo6u3y4o2Gwn82nwb-q7oc81t8boc87m221Fwgo9oO0-E4a3a4oaEnxO0Bo7O2l2Utwqo5W1ywiE4u9x-3m1mzXw8W58jwGzEaE5e3ym2SU4i5oe8cEW4-5pUfEdK261eBx_wHwoE2mwLyEbUGdG1QwVwwwOg2ZwhEkxebwHwKG4UrwFg2fwxyo566k1fxC13xecwBwWzUlwEKufxamEbbxG1fBG2-0P846fwk83KwHwOyUqxG0K83jxG',
    '__csr': 'g9Q252G3Y7a13ZiNcahYl2_93RnfMx6hk9T7NdiH_PYiBSzil9bWdiRn-J9sQG8HVThiBFFHHETFfmzejqb-TZybmh4HV9nK-Op9fX9mZ8Bt4sz-ObpGQiqmHAF9nFqWHHWteF8DKqiujpeiFampGWGgzWiCF3AAVGuiit9plhqF6iGnKXAnBoCiii5QFGWGKbAJ4Wjrgy8_DVirhAp4yVVHyB-QXxmQy7xa-y1i8HKFFbiAAJ2pbpudzpuqFahByooUpABXz9p9pXDLUy4-qhqxi6HUCmmriDQaxupfgF4gpz8G4FEB5pEjx6qF8kCHwxUjCgybjGbyaCCxe6vmm8BCgC8zqKmdGVEyi4k4oPxy4u3u469xm49k78S9yUcUKm2ai2FKu7F8lwgWxaQ5oOErxq222O8y8uwwGEkgcoO6Ukw_wik2eUKF8-68swBxy488EeE8US1gz8mwYgap8eUc88UO3e8w9S3m1jg9k0iO267o3S85QU4W0A8ixeqfwtUC9h7o2yxp7wFU8otU463R0oogxmE5y1exe4U0JDwvo0Yqq02Xe0uLyU3dxW9w0AFwbh0iEdUlg0AFwMo4C04N4081geUnw0vn806N204ek38U7i0C8cEjxu0dfo2uyA1Vg4cw4eaQ0hR3E3azoB04fw2U80xu0LQ3q7EG0KS0G8vpE9y00w0w8F0Hw5Yw7sw1cO0Joa3023ECbw13p1W0enG5Q6K0XE0ej85S0pWdggc2u05AEGE1PU3ayU1u810U982ow820KE3swXAyE23w55x9wdS07yEqw9-2W0q-awai0i22i0Wiw10e0U8S9w',
    '__hsdp': 'g4MwYAgNmwEwhEixWi8AF34ey8423V0kA2t8gwOwjgIGfEO6qiqlEePY4G6x9jgRj1eoIgwhhA5kAmSiyAGHOhkx3H8B291h2Gh624Gh0KwXp5cQh9qH3YH1gCkh8Ay5W9exW1iw84BexGb2V13kbkhEgN26NYdO6L4tsiGogiba6FUk9aQp29ajzFCialByEJ1p5VoCEhyowwwkHiIWGd8fjAicigk4mXymdzd74124k252EtwKBBaHl2mm56dkywxzA8nopy8neU88nIx4q74hAP9d3K49FXw_oaS25olyEswSxmu3uufChE84ijyUCdAxXgFe2y68F6wJxx7CoF1q267Q3aexeh0GwhE9K0pIzg2ewakg119wwgebg98b9U2mw9Kaw-Vta0S8y3u0ia1OwbS19wrU52u7EbU2VxO2a0Yo8E14o7-bwcu48nz83fw2FE0Ry8xS1jwg81786G583Dw5wzo24w4NwtUO0Q82Pw821Vwj83Uwca0O86G0ju2O6o5a3O0k20UE0xe1rw5Pw2p8pxa0uS0Oo27wk82Gw5Ywe-0NE6mawMwbq367o',
    '__hblp': '0wDigcA84fl7CUd87NwiU2xwjE-bUCcx62C1mK2u0XU98ym9CyEqxa3Ki8yo9o5-1UxOfxC262S3V7gojwIx2bwMwUxammayolKUG22Upxa1sxWu1dK68e45E668U5y7EjyU5K2i4UpwDwXxei1uxOeU8U8USQ4Ukxyag4Sfzomxupoycyrz426exei2qi5EbV88u2-322aUa83GGUny8eEkxWFooyU46Ud82azUdbyooBAGbK1Pxa1ewj8G10BGK0REy1vy8fE26CwAwsE7C6o22wo8pwLCDxW2-byo2zCUjy8Gewi8iwsU8o8EO3mewIw9bCAwiE8HyU20xS2y4898aUDxm5Eowi8y1mx6iqawk8yu0si3y15wpo4O1Rw_wCw9G1qwkUy7pU4K10wIwb6i3y3e3q583Dw5wzpoiwqU3QwAgmwCxG9xSdz8dE-2i1oyUb8lixO1fwTwQxe1JUCi17wfy9wby0I8nyEdoao6G3y1Bxy58b8pDw8u1lzosy982NwsE6-2W9xS3-ew9-0IUpz8cUgyqwaK7of86C1uy81fE7C13xB16fxa3y0Yo722qu0N998mwqU52E-ewTwYzFbwg_g5m0So7i1cwJwrE4yUG2G329yEpxq1Ewjocomwp985B0',
    '__sjsp': 'g4MwYAgNmwEwhEixWi8AF34ey8423V0kA2t8gwOx23AbazWcxCACBq3IX2Yh8xEikQdkMjCb484kp1l9eF48aiGL95i4eIzNJAb8jqAD25Ah3NX35S9Ch4mmf8x0y2915ll4joYUEVE8Am2QQhz1zQ5Kfi4Qkx-lBQAewMz4f45ogj9wYsEJ299UWp5yZx2bxt5U-2B1x1ad848CEUDoijzU9Emx50xg6Vk3BK310tonz88Qh3V4486dwHo987i1lxup0DgbU9kag5y1fw1aR0',
    '__comet_req': '15',
    'fb_dtsg': 'NAftXLnC2U-1hwyyH8t6rPemLqdG-Xt3-aq1LNnX0cecDKlTPcZY9zg:41:1774927985',
    'jazoest': '25492',
    'lsd': 'XQEt9R0Qsk4bNgg2AWrGOz',
    '__spin_r': '1036367459',
    '__spin_b': 'trunk',
    '__spin_t': '1775005263',
    '__crn': 'comet.fbweb.CometProfileTimelineListViewRoute',
    'fb_api_caller_class': 'RelayModern',
    'fb_api_req_friendly_name': 'ProfileCometTimelineFeedRefetchQuery',
    'server_timestamps': 'true',
    'variables': '{"afterTime":null,"beforeTime":null,"count":3,"cursor":"Cg8Ob3JnYW5pY19jdXJzb3IJAAAB2kFRSFNEdXQtek1nbG9iSEF0bjFsLUJ5VE9aalp5N2NFVnJoRTVZVDRFd1RGcm5fZ0N1Wm9sWjBjQUZYazZZczVCenpRb3k0XzhmSlFLSjQ0SktzV1g0SzZMWTc0R1hJQkpIcGQ2UVQ2LXd3M1o2bkY0UUdGZlR6OWlNYlRPeTNfRnZnZjdsUVJXZ3pZT1pjeEF5TnNjeG9ZRXBCaHF1Z3l6dW1xRHJKNzM4TE9FSDJieFlCM2NPcEJfc3BNZ1M1ZGtLZV9GMmV2QkRDTVBQU2t5VXVoR3k0VEJCdXBKUEFXampuay1TbkRCbFdHRGx0T19OakctbkREazdIUXNPb1duMTNEaG01cEJ5VEhDM0JUOVAyMFRMZlBObUZaZHBpX1dUY0ZwTURybk9wUDB5aVhzV3NBY3RLa0JsWlRjaGt4Y1RHTHpBZWRHS2lhNjA5UHdtUzRUYmZuYjhWUks1d1piTE1NeVBzYXFUaXlwajc2ZWJCRWJrTk1jWS1PbnE3WllfTW1zajFKcnVOb01iVEtSSElxWGNSNVU0dEtyT1hmbWJ3YzhrbDZlX21zZ1R3VnUyY1R6R096RVVWLUwxczFTT2Rfb2FiNTk4MjZsZXBDTWJibFl3US1Bdw8JYWRfY3Vyc29yDg8PZ2xvYmFsX3Bvc2l0aW9uAgAPBm9mZnNldAIADxBsYXN0X2FkX3Bvc2l0aW9uAv8B","feedLocation":"TIMELINE","feedbackSource":0,"focusCommentID":null,"memorializedSplitTimeFilter":null,"omitPinnedPost":true,"postedBy":{"group":"OWNER"},"privacy":null,"privacySelectorRenderLocation":"COMET_STREAM","referringStoryRenderLocation":null,"renderLocation":"timeline","scale":1,"stream_count":1,"taggedInOnly":null,"trackingCode":"AZZ2u2QfPPwwCujQ0USIZ__2Q7bKv51sb_a5jqG6qHfSmGa2nO7vIA9PZdowIY9rQBorJhJu5CqSBNMDUpVprqwxeSzsz3j2zLjvi4z4Ia21yZW_iKzhOVARvMCz6LCkF2p62YYHI9kJpNPfdzZQWuuX2khFuHU3iBHRUGSxxWLKB3DCGYlClxx8OCf14CAV5bl6l0Dt8JQhpnRBwwlxz_iS","useDefaultActor":false,"id":"100024591304970","__relay_internal__pv__GHLShouldChangeAdIdFieldNamerelayprovider":true,"__relay_internal__pv__GHLShouldChangeSponsoredDataFieldNamerelayprovider":true,"__relay_internal__pv__CometFeedStory_enable_post_permalink_white_space_clickrelayprovider":false,"__relay_internal__pv__CometUFICommentActionLinksRewriteEnabledrelayprovider":false,"__relay_internal__pv__CometUFICommentAvatarStickerAnimatedImagerelayprovider":false,"__relay_internal__pv__IsWorkUserrelayprovider":false,"__relay_internal__pv__TestPilotShouldIncludeDemoAdUseCaserelayprovider":false,"__relay_internal__pv__FBReels_deprecate_short_form_video_context_gkrelayprovider":true,"__relay_internal__pv__FBReels_enable_view_dubbed_audio_type_gkrelayprovider":true,"__relay_internal__pv__CometImmersivePhotoCanUserDisable3DMotionrelayprovider":false,"__relay_internal__pv__WorkCometIsEmployeeGKProviderrelayprovider":false,"__relay_internal__pv__IsMergQAPollsrelayprovider":false,"__relay_internal__pv__FBReelsMediaFooter_comet_enable_reels_ads_gkrelayprovider":true,"__relay_internal__pv__CometUFIReactionsEnableShortNamerelayprovider":false,"__relay_internal__pv__CometUFICommentAutoTranslationTyperelayprovider":"ORIGINAL","__relay_internal__pv__CometUFIShareActionMigrationrelayprovider":true,"__relay_internal__pv__CometUFISingleLineUFIrelayprovider":true,"__relay_internal__pv__CometUFI_dedicated_comment_routable_dialog_gkrelayprovider":true,"__relay_internal__pv__FBReelsIFUTileContent_reelsIFUPlayOnHoverrelayprovider":true,"__relay_internal__pv__GroupsCometGYSJFeedItemHeightrelayprovider":206,"__relay_internal__pv__ShouldEnableBakedInTextStoriesrelayprovider":false,"__relay_internal__pv__StoriesShouldIncludeFbNotesrelayprovider":true}',
    'doc_id': '26199918962952281',
}

while True:
    response = requests.post('https://www.facebook.com/api/graphql/', cookies=cookies, headers=headers, data=data)
    # print(response.text)

    raw = response.text.replace("for (;;);", "")

    # lấy dòng JSON đầu tiên
    first_json_line = raw.splitlines()[0]

    data_json = json.loads(first_json_line)
    # print(str(data_json["data"]["node"]["timeline_list_feed_units"]["edges"][0])[:200])

    node = data_json["data"]["node"]["timeline_list_feed_units"]["edges"][0]["node"]

    results = []

    try:
        # 🔹 name + url
        name = node["feedback"]["owning_profile"]["name"] if node.get("feedback", {}).get("owning_profile") else None
        # print(name)
        url =node["comet_sections"]["content"]["story"]["actors"][0]["url"] if node.get("comet_sections", {}).get("content", {}).get("story", {}).get("actors") else None
        # name = actors[0].get("name") if actors else None
        # url = actors[0].get("url") if actors else None

        results.append({
            "name": name,
            "url": url,
        })

        # 🔹 text
        try:
            text = node["comet_sections"]["content"]["story"]["comet_sections"]["message"]["story"]["message"]["text"]
        except:
            text = node.get("message", {}).get("text", "")

        results.append({
            "text": text,
        })

        # 🔹 time (timestamp → readable)
        timestamp = node["comet_sections"]["timestamp"]["story"]["creation_time"]
        time_str = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S") if timestamp else None

        # # 🔹 like
        # like_count = node["comet_sections"]["feedback"]["story"]["story_ufi_container"]["story"]["feedback_context"]["feedback_target_with_context"]["comet_ufi_summary_and_actions_renderer"]["feedback"]["top_reaction"]["edges"]
        # print(like_count)

        # # 🔹 comment
        # comment_count = node.get("feedback", {}).get("comment_count", {}).get("total_count", 0)


    except Exception as e:
        print("Error extracting data:", e)

    # Print elements from results array
    print('name: ', results[0].get('name'))
    print('url: ', results[0].get('url'))
    print('text: ', results[1].get('text'))
    print('time: ', time_str)
    print('---'*20)

    sleep(5)