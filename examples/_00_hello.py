import lvgl as lv

def main():
    scr=lv.obj()
    label=lv.label(scr)
    label.set_text('Hello ST7788')
    label.center()
    lv.scr_load(scr)
