# Command Mode

## Mode Transition

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| guinormal, gn | \<to_gui_normal\> | tiny |
| resident | \<to_resident\> | tiny |
| insert, i | \<to_insert\> | tiny |
| gv, guivisual | \<to_gui_visual\> | big |


## System Commands

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| exit | \<exit\> | tiny |
| sleep | \<sleep\> | tiny |
| help | \<help\> | tiny |
| set | \<set\> | tiny |
| {mode}map | \<{mode}map\> | tiny |
| {mode}noremap | \<{mode}noremap\> | tiny |
| {mode}unmap | \<{mode}unmap\> | tiny |
| {mode}mapclear | \<{mode}mapclear\> | tiny |
| com, command | \<command\> | tiny |
| delcommand, delc | \<delcommand\> | tiny |
| comc, comclear | \<comclear\> | tiny |
| source, so | \<source\> | tiny |
| autocmd | \<autocmd_add\> | tiny |
| autocmd! | \<autocmd_del\> | tiny |


## Window Open/Close

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| cl, close | \<close_current_window\> | small |
| new | \<open_new_window\> | small |
| sp, split | \<open_new_window_with_hsplit\> | small |
| vs, vsplit | \<open_new_window_with_vsplit\> | small |


## Window Select

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| switch, sw | \<switch_window\> | small |


## Window Resize

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| resizer, winresizer | \<window_resizer\> | small |
| only, on, max | \<maximize_current_window\> | small |
| hi, min, hide | \<minimize_current_window\> | small |
| lsp, lsplit | \<snap_current_window_to_left\> | small |
| rsp, rsplit | \<snap_current_window_to_right\> | small |
| tsp, tsplit | \<snap_current_window_to_top\> | small |
| bsp, bsplit | \<snap_current_window_to_bottom\> | small |
| arrange | \<arrange_windows\> | small |
| reload | \<reload_current_window\> | small |
| rot, rotate | \<rotate_windows\> | small |
| rerot, rerotate | \<rotate_windows_in_reverse\> | small |
| exchange | \<exchange_window_with_nearest\> | small |
| vertical\<space\>resize, vert\<space\>res | \<resize_window_width\> | small |
| vert\<space\>res\<space\>+, vertical\<space\>resize\<space\>+ | \<increase_window_width\> | small |
| vertical\<space\>resize\<space\>-, vert\<space\>res\<space\>- | \<decrease_window_width\> | small |
| res, resize | \<resize_window_height\> | small |
| res\<space\>+, resize\<space\>+ | \<increase_window_height\> | small |
| resize\<space\>-, res\<space\>- | \<decrease_window_height\> | small |


## Process Launcher

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| ! | \<start_external\> | small |
| e, edit, execute | \<execute\> | small |
| shell, sh, term, terminal | \<start_shell\> | small |


| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| edinormal, en | \<to_edi_normal\> | normal |
| ev, edivisual | \<to_edi_visual\> | normal |
| evl, edivisualline | \<to_edi_visual_line\> | normal |
| md, mkdir | \<makedir\> | huge |


## Shortcut

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| w | \<save\> | normal |
| vdprev | \<switch_to_left_vdesktop\> | big |
| vdnext | \<switch_to_right_vdesktop\> | big |
| closev | \<close_current_vdesktop\> | big |
| tv, taskview, vdesktop\<space\>list | \<taskview\> | big |
| tabprevious | \<switch_to_left_tab\> | big |
| tabnext | \<switch_to_right_tab\> | big |
| tabnew | \<open_new_tab\> | big |
| tabclose, q, q! | \<close_current_tab\> | big |
| ex, explorer | \<start_explorer\> | big |
| start, win | \<open_startmenu\> | big |
| find, open | \<open\> | big |
| forward | \<forward_ui_navigation\> | big |
| backward | \<backward_ui_navigation\> | big |
| decide | \<decide_focused_ui_object\> | big |


## Vim Emulation

| Trigger Commands | Called Commands | source_type |
| --- | --- | --- |
| - | \<move_caret_up\> | normal |
| + | \<move_caret_down\> | normal |
| \<num\> | \<jump_caret_to_BOF\> | normal |


