"""
Helper formatting utilities for SA-1 question solutions adhering strictly to AGENTS.md
"""

def format_row(num, title, items):
    list_items = ""
    for idx, itm in enumerate(items, 1):
        is_final = itm.get("final", False)
        final_class = ' class="sol-item-final"' if is_final else ""
        content = itm.get("content", "")
        list_items += f'  <li{final_class}><span class="sol-item-num">{idx}.</span> {content}</li>\n'
    
    return (
        f'<div class="sol-item-row">\n'
        f'    <span class="sol-item-num">{num}.</span>\n'
        f'    <div class="sol-item-content">\n'
        f'        <span class="sol-item-title">{title}:</span> \n'
        f'        <span class="sol-item-text"><ul class="sol-list">\n{list_items}</ul></span>\n'
        f'    </div>\n'
        f'</div>'
    )
