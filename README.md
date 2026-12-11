# Firefox-No-Nova

This is a simple python script to disabled the 'new' Nova UI within the new Firefox update. It has to be done like this, you could ofc also manually do it but this would be faster.

If you were to look at `about:config` there is a option for `browser.nova.enabled` that is true for most and also locked to being able to change. If you want to restore it or turn it back on you can, after running the script it will be false and unlocked so you can freely edit it whenever you want.

> You might have to re-apply it every update

**Requirements**
- Administrator
- Firefox being closed
- Python 3.10 or newer

# Preview
<img src="media/preview.png" width="1000">
