#!/usr/bin/python3
# -*- coding: UTF-8 -*-

from skl_shared.localize import _
from skl_shared.message.controller import Message, rep

from table.controller import TABLE
from search.logic import Search as lgSearch
from search.gui import Search as guiSearch


class Search:
    
    def __init__(self):
        self.Shown = False
        self.logic = lgSearch()
        self.gui = guiSearch()
        self.set_bindings()
        self.gui.ent_src.focus()
    
    def toggle(self):
        if self.Shown:
            self.close()
        else:
            self.show()
    
    def clear(self):
        self.gui.clear()
        self.show()
    
    def close(self):
        self.Shown = False
        self.gui.close()
    
    def show(self):
        self.Shown = True
        self.gui.show()
        self.gui.centralize()
    
    def set_bindings(self):
        self.gui.bind(('Esc',), self.close)
        self.gui.ent_src.bind(('Return',), self.solve_enter)
        self.gui.ent_src.widget.mousePressEvent = self.gui.ent_src.select_all
        self.gui.btn_srp.set_action(self.search_prev)
        self.gui.btn_srn.set_action(self.search_next)
        self.gui.btn_cls.action = self.close
        self.gui.btn_clr.action = self.clear
        self.gui.btn_cls.set_action()
        self.gui.btn_clr.set_action()
        self.gui.sig_close.connect(self.close)
    
    def solve_enter(self):
        # Determine which search button has focus, if none of them - search next
        if self.gui.btn_srp.has_focus():
            self.search_prev()
        elif self.gui.btn_clr.has_focus():
            self.clear()
        elif self.gui.btn_cls.has_focus():
            self.close()
        else:
            self.search_next()
    
    def reset(self):
        TABLE.update_cell()
        self.logic.reset(self.gui.ent_src.get(), self.gui.cbx_cas.get())
    
    def search_next(self):
        f = '[MClient] search.controller.Search.search_next'
        self.reset()
        block_start = self.logic.search_start()
        if not block_start:
            mes = _('No matches!')
            Message(f, mes, True).show_info()
            return
        block_next = self.logic.search_next()
        if not block_next:
            mes = _('The end has been reached. Searching from the start.')
            Message(f, mes, True).show_info()
            TABLE.logic.block = block_start
            TABLE.select()
            return
        TABLE.logic.block = block_next
        TABLE.select()
    
    def search_prev(self):
        f = '[MClient] search.controller.Search.search_prev'
        self.reset()
        block_end = self.logic.search_end()
        if not block_end:
            mes = _('No matches!')
            Message(f, mes, True).show_info()
            return
        block_prev = self.logic.search_prev()
        if not block_prev:
            mes = _('The start has been reached. Searching from the end.')
            Message(f, mes, True).show_info()
            TABLE.logic.block = block_end
            TABLE.select()
            return
        TABLE.logic.block = block_prev
        TABLE.select()


SEARCH = Search()
