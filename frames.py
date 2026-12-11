import time

from playwright.sync_api import Page


def test_frames1(page:Page):

    page.goto("https://ui.vision/demo/webtest/frames/")

    #Process1 to get from url
    # frame1= page.frame(url="https://ui.vision/demo/webtest/frames/frame_1")

    #count total frame on page
    # frame_count =  page.frames
    # print(len(frame_count))
    # for index, frame in enumerate(frame_count, start=1):
    #     print(f"Frame {index}")
    #     print(f"  Name : {frame.name}")
    #     print(f"  URL  : {frame.url}")
    #     print("-" * 50)


    # Process2 to get from locator
    # frame1= page.frame_locator("frame[src='frame_1.html']")
    # frame1_text= frame1.get_by_text("Frame Test Page")
    # print(frame1_text.inner_text())
    # frame1.locator("input[name='mytext1']").fill("This is frame 1")
    # time.sleep(3)

# def test_frames2(page:Page):
#
#     page.goto("https://ui.vision/demo/webtest/frames/")
#
#     frame2 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_2").child_frames
    # print(f"frame 3frames---{len(frame2)}")
    # frame2_input= frame2.locator("input[name='mytext2']")
    # frame2_input.fill("this is from frame 2")
    # frame2_text= frame2.get_by_text("Frame2")
    # print(frame2_text)


def test_frames3(page:Page):

    page.goto("https://ui.vision/demo/webtest/frames/")

    frame3= page.frame(url="https://ui.vision/demo/webtest/frames/frame_3").child_frames
    print(f"frame 3frames---{len(frame3)}")
