# GUI Normal Mode

## Mode Transition

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<esc-left\>, \<ctrl-]\> | \<to_gui_normal\> | tiny |
| \<esc-down\> | \<to_resident\> | tiny |
| : | \<to_command\> | tiny |
| i | \<click_left\>\<to_insert\> | tiny |
| v | \<to_gui_visual\> | big |


## Mouse Movement

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<bs\>, \<left\>, h | \<move_cursor_left\> | tiny |
| \<right\>, l, \<space\> | \<move_cursor_right\> | tiny |
| \<up\>, -, k | \<move_cursor_up\> | tiny |
| +, j, \<down\> | \<move_cursor_down\> | tiny |


## Mouse Clicking

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| o | \<click_left\> | tiny |
| a | \<click_right\> | tiny |


## Mouse Scrolling

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<c-k\>, \<c-y\> | \<scroll_up\> | tiny |
| \<c-e\>, \<c-j\> | \<scroll_down\> | tiny |
| \<c-u\> | \<scroll_up_halfpage\> | tiny |
| \<c-d\> | \<scroll_down_halfpage\> | tiny |
| \<c-b\> | \<scroll_up_onepage\> | tiny |
| \<c-f\> | \<scroll_down_onepage\> | tiny |
| zh, \<c-h\> | \<scroll_left\> | tiny |
| zl, \<c-l\> | \<scroll_right\> | tiny |
| zh | \<scroll_left_halfpage\> | tiny |
| zl | \<scroll_right_halfpage\> | tiny |


## Mouse Jumping

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| 0, \<home\>, ^ | \<jump_cursor_to_left\> | tiny |
| $, \<end\> | \<jump_cursor_to_right\> | tiny |
| gg | \<jump_cursor_to_top\> | tiny |
| G | \<jump_cursor_to_bottom\> | tiny |
| gm | \<jump_cursor_to_hcenter\> | tiny |
| M | \<jump_cursor_to_vcenter\> | tiny |
| t | \<jump_cursor_to_active_window\> | tiny |


## Complex Mouse Controls

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| f | \<jump_cursor_with_keybrd_layout\> | tiny |
| FF, Fo | \<easyclick\>\<click_left\> | tiny |
| Fa | \<easyclick\>\<click_right\> | tiny |
| Fm | \<easyclick\>\<click_mid\> | tiny |
| Fh | \<easyclick\> | tiny |
| Ft | \<focus_textarea\> | tiny |
| \<ctrl-m\> | \<gridmove\> | tiny |
| AA, Ao | \<easyclick_all\>\<click_left\> | tiny |
| Aa | \<easyclick_all\>\<click_right\> | tiny |
| Am | \<easyclick_all\>\<click_mid\> | tiny |
| Ah | \<easyclick_all\> | tiny |


## Window Open/Close

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-w\>n | \<open_new_window\> | small |
| \<C-w\>q, \<C-w\>c | \<close_current_window\> | small |


## Window Select

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-w\>h | \<select_left_window\> | small |
| \<C-w\>l | \<select_right_window\> | small |
| \<C-w\>k | \<select_upper_window\> | small |
| \<C-w\>j | \<select_lower_window\> | small |
| \<C-w\>s | \<switch_window\> | small |


## Window Movement

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-w\>\<C-h\> | \<move_window_left\> | small |
| \<C-w\>\<C-l\> | \<move_window_right\> | small |
| \<C-w\>\<C-k\> | \<move_window_up\> | small |
| \<C-w\>\<C-j\> | \<move_window_down\> | small |


## Window Resize

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-w\>= | \<arrange_windows\> | small |
| \<C-w\>r | \<rotate_windows\> | small |
| \<C-w\>R | \<rotate_windows_in_reverse\> | small |
| \<C-w\>x | \<exchange_window_with_nearest\> | small |
| \<C-w\>\<gt\> | \<increase_window_width\> | small |
| \<C-w\>\<lt\> | \<decrease_window_width\> | small |
| \<C-w\>+ | \<increase_window_height\> | small |
| \<C-w\>- | \<decrease_window_height\> | small |
| \<C-w\>u | \<maximize_current_window\> | small |
| \<C-w\>d | \<minimize_current_window\> | small |
| \<C-w\>\<Left\>, \<C-w\>H | \<snap_current_window_to_left\> | small |
| \<C-w\>L, \<C-w\>\<Right\> | \<snap_current_window_to_right\> | small |
| \<C-w\>K | \<snap_current_window_to_top\> | small |
| \<C-w\>J | \<snap_current_window_to_bottom\> | small |
| \<C-w\>e | \<window_resizer\> | small |


| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| I, \<esc-right\>, \<ctrl-[\> | \<click_left\>\<to_edi_normal\> | normal |


## Hotkey

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| V | \<select_all\> | big |
| y, yy, Y | \<hotkey_copy\> | big |
| P, p | \<hotkey_paste\> | big |
| D, dd | \<hotkey_cut\> | big |
| x, \<Del\> | \<hotkey_delete\> | big |
| X | \<hotkey_backspace\> | big |
| \<C-r\> | \<redo\> | big |
| U, u | \<undo\> | big |
| \<C-v\>h | \<switch_to_left_vdesktop\> | big |
| \<C-v\>l | \<switch_to_right_vdesktop\> | big |
| \<C-v\>n | \<create_new_vdesktop\> | big |
| \<C-v\>q | \<close_current_vdesktop\> | big |
| \<C-v\>s | \<taskview\> | big |
| gT | \<switch_to_left_tab\> | big |
| gt | \<switch_to_right_tab\> | big |
| /, ? | \<search_pattern\> | big |
| \<gt\> | \<goto_next_page\> | big |
| \<lt\> | \<goto_prev_page\> | big |
| \<win\> | \<open_startmenu\> | big |


