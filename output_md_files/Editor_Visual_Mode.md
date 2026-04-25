# Editor Visual Mode

## Mode Transisiton

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<Esc-Left\>, \<ctrl-]\> | \<to_gui_normal\> | normal |
| \<Esc-Down\> | \<to_resident\> | normal |
| : | \<to_command\> | normal |
| \<ctrl-[\>, \<Esc-Right\> | \<to_edi_normal\> | normal |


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


## Caret Movement on Vim Emulation

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| \<BS\>, \<C-h\>, \<Left\>, h | \<move_caret_left\> | normal |
| l, \<Space\>, \<Right\> | \<move_caret_right\> | normal |
| gk, \<C-p\>, \<Up\>, -, k | \<move_caret_up\> | normal |
| j, gj, \<C-n\>, \<Down\>, \<Enter\>, +, \<C-m\> | \<move_caret_down\> | normal |
| w | \<move_fwd_word_simple\> | normal |
| b | \<move_bck_word_simple\> | normal |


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
| y | \<yank_highlight_text\> | normal |
| X, d, x | \<delete_highlight_text\> | normal |
| c, S, s | \<change_highlight_text\> | normal |


