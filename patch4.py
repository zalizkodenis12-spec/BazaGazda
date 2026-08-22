import sys
import re

with open('update_catalog.py', 'r', encoding='utf-8') as f:
    upd = f.read()

# 1. Inject YADEA brand fix into python loop
if "p['brand'] = 'YADEA'" not in upd:
    old_loop = """for p in products:
    if p.get('_src_img'):
        p['images'] = [p['_src_img']]"""
    
    new_loop = """for p in products:
    if p.get('_src_img'):
        p['images'] = [p['_src_img']]
    if 'yadea' in p.get('name', '').lower():
        p['brand'] = 'YADEA'"""
    
    upd = upd.replace(old_loop, new_loop)

# 2. Add transport to CATEGORIES
if "{ id:'transport'" not in upd:
    upd = upd.replace(
        "  { id:'gospodarchi',  name:'Господарчі товари',      desc:'Для саду і городу', img:'assets/images/для  дому.jpg' }",
        "  { id:'gospodarchi',  name:'Господарчі товари',      desc:'Для саду і городу', img:'assets/images/для  дому.jpg' },\n  { id:'transport',    name:'Електротранспорт',       desc:'Скутери, електроскутери', img:'assets/images/транспорт.jpg' }"
    )

# 3. Add transport filter logic
if "cat === 'transport'" not in upd:
    old_filter = """    } else if (cat === 'technika') {
        rawBrands = rawBrands.filter(function(b) { return b.toLowerCase().includes('grunhelm'); });
    }"""
    
    new_filter = """    } else if (cat === 'technika') {
        rawBrands = rawBrands.filter(function(b) { return b.toLowerCase().includes('grunhelm'); });
    } else if (cat === 'transport') {
        var allowedTrans = ['forte', 'yadea'];
        rawBrands = rawBrands.filter(function(b) {
            var bLower = b.toLowerCase();
            return allowedTrans.some(function(al) { return bLower.includes(al); });
        });
    }"""
    
    upd = upd.replace(old_filter, new_filter)

with open('update_catalog.py', 'w', encoding='utf-8') as f:
    f.write(upd)
print("update_catalog.py patched!")
