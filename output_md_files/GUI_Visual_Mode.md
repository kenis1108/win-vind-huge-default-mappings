# GUI Visual Mode

## Mode Transition

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<Esc-Left\>, \<ctrl-]\> | \<to_gui_normal\> | big |
| \<Esc-Down\> | \<to_resident\> | big |


## Mouse Movement

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<BS\>, \<Left\>, h | \<move_cursor_left\> | big |
| l, \<Space\>, \<Right\> | \<move_cursor_right\> | big |
| \<Up\>, -, k | \<move_cursor_up\> | big |
| +, j, \<Down\> | \<move_cursor_down\> | big |


## Mouse Jumping

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| 0, \<Home\>, ^ | \<jump_cursor_to_left\> | big |
| $, \<End\> | \<jump_cursor_to_right\> | big |
| gg | \<jump_cursor_to_top\> | big |
| G | \<jump_cursor_to_bottom\> | big |
| gm | \<jump_cursor_to_hcenter\> | big |
| M | \<jump_cursor_to_vcenter\> | big |


## Mouse Scrolling

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-y\>, \<C-k\> | \<scroll_up\> | big |
| \<C-j\>, \<C-e\> | \<scroll_down\> | big |
| \<C-u\> | \<scroll_up_halfpage\> | big |
| \<C-d\> | \<scroll_down_halfpage\> | big |
| \<C-b\> | \<scroll_up_onepage\> | big |
| \<C-f\> | \<scroll_down_onepage\> | big |
| zh, \<C-h\> | \<scroll_left\> | big |
| zl, \<C-l\> | \<scroll_right\> | big |
| zH | \<scroll_left_halfpage\> | big |
| zL | \<scroll_right_halfpage\> | big |


## Hotkey

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| y, yy, Y | \<hotkey_copy\> | big |
| P, p | \<hotkey_paste\> | big |
| D, dd | \<hotkey_cut\> | big |
| x, \<Del\> | \<hotkey_delete\> | big |
| X | \<hotkey_backspace\> | big |


