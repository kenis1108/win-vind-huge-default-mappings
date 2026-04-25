# Editor Normal Mode

## Mode Transition

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<Esc-Left\>, \<ctrl-]\> | \<to_gui_normal\> | normal |
| \<Esc-Down\> | \<to_resident\> | normal |
| : | \<to_command\> | normal |
| i | \<to_insert\> | normal |
| v | \<to_edi_visual\> | normal |
| V | \<to_edi_visual_line\> | normal |


## Scrolling

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-y\>, \<C-k\> | \<scroll_up\> | normal |
| \<C-j\>, \<C-e\> | \<scroll_down\> | normal |
| \<C-u\> | \<scroll_up_halfpage\> | normal |
| \<C-d\> | \<scroll_down_halfpage\> | normal |
| \<C-b\> | \<scroll_up_onepage\> | normal |
| \<C-f\> | \<scroll_down_onepage\> | normal |
| zh, \<C-h\> | \<scroll_left\> | normal |
| zl, \<C-l\> | \<scroll_right\> | normal |
| zH | \<scroll_left_halfpage\> | normal |
| zL | \<scroll_right_halfpage\> | normal |


## Shortcut

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<C-r\> | \<redo\> | normal |
| U, u | \<undo\> | normal |
| gT | \<switch_to_left_tab\> | normal |
| gt | \<switch_to_right_tab\> | normal |
| /, ? | \<search_pattern\> | normal |


## Mode Transition on Vim Emulation

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| I, gI | \<to_insert_BOL\> | normal |
| a | \<to_insert_append\> | normal |
| A | \<to_insert_EOL\> | normal |
| o | \<to_insert_nlbelow\> | normal |
| O | \<to_insert_nlabove\> | normal |


## Caret Movement on Vim Emulation

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<BS\>, \<C-h\>, \<Left\>, h | \<move_caret_left\> | normal |
| l, \<Space\>, \<Right\> | \<move_caret_right\> | normal |
| gk, \<C-p\>, \<Up\>, -, k | \<move_caret_up\> | normal |
| j, gj, \<C-n\>, \<Down\>, \<Enter\>, +, \<C-m\> | \<move_caret_down\> | normal |
| w | \<move_fwd_word\> | normal |
| b | \<move_bck_word\> | normal |
| W | \<move_fwd_bigword\> | normal |
| B | \<move_bck_bigword\> | normal |
| e | \<move_end_word\> | normal |
| E | \<move_end_bigword\> | normal |
| ge | \<move_bckend_word\> | normal |
| gE | \<move_bckend_bigword\> | normal |


## Caret Jumping on Vim Emulation

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| 0, g0, \<Home\> | \<jump_caret_to_BOL\> | normal |
| $, g$, \<End\> | \<jump_caret_to_EOL\> | normal |
| gg | \<jump_caret_to_BOF\> | normal |
| G | \<jump_caret_to_EOF\> | normal |


## Edit on Vim Emulation

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| yy, Y | \<yank_line\> | normal |
| y | \<yank_with_motion\> | normal |
| p | \<put_after\> | normal |
| P | \<put_before\> | normal |
| dd | \<delete_line\> | normal |
| D | \<delete_line_until_EOL\> | normal |
| x, \<Del\> | \<delete_after\> | normal |
| X | \<delete_before\> | normal |
| J | \<join_next_line\> | normal |
| r | \<replace_char\> | normal |
| R | \<replace_sequence\> | normal |
| ~ | \<switch_char_case\> | normal |
| d | \<delete_with_motion\> | normal |
| c | \<change_with_motion\> | normal |
| S, cc | \<change_line\> | normal |
| s | \<change_char\> | normal |
| C | \<change_until_EOL\> | normal |
| . | \<repeat_last_change\> | normal |


