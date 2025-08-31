
import lvgl as lv
import ujson as json

def load_config():
    try:
        with open("/kit/config.json","r") as f:
            return json.load(f)
    except:
        with open("/kit/config.example.json","r") as f:
            return json.load(f)

def init_display(cfg):
    # TODO: add actual ST7788 init here
    pass

def main():
    lv.init()
    cfg = load_config()
    init_display(cfg)
    from examples import _00_hello
    _00_hello.main()

if __name__ == "__main__":
    main()
