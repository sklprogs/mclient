#!/usr/bin/python3
# -*- coding: UTF-8 -*-

from skl_shared.localize import _
from skl_shared.message.controller import rep, Message

from config import CONFIG
from articles import ARTICLES
from instance import Column as iColumn

''' This is a constant value and should be changed only when new fixed types are
    introduced (or if blocks with empty text are no longer allowed). '''
FIXED_COLNUM = 6


class AllTypes:
    
    def __init__(self):
        self.types = {'source': _('Sources'), 'dic': _('Dictionaries')
                     ,'subj': _('Subjects'), 'wform': _('Word forms')
                     ,'speech': _('Parts of speech')
                     ,'transc': _('Transcriptions'), '': _('Do not set')}
    
    def get_title(self, type_):
        try:
            return self.types[type_]
        except KeyError:
            return _('Do not set')
    
    def get_type(self, title):
        for type_ in self.types:
            if self.types[type_] == title:
                return type_
        return ''



class Column(iColumn):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
    def set_type(self):
        f = '[MClient] columns.Column.set_type'
        if not CONFIG.Success:
            rep.cancel(f)
            return
        self.type = CONFIG.new['columns'][str(self.no+1)]['type']
    
    def _set_fixed_width(self):
        try:
            self.width = CONFIG.new['columns']['by_type'][self.type]['width']
        except KeyError:
            pass
    
    def set_width(self):
        f = '[MClient] columns.Column.set_width'
        if not CONFIG.Success:
            rep.cancel(f)
            return
        if self.no < FIXED_COLNUM:
            self._set_fixed_width()
        else:
            self.width = CONFIG.new['columns']['terms']['width']
    
    def add(self, no):
        f = '[MClient] columns.Column.add'
        if not CONFIG.Success:
            rep.cancel(f)
            return
        self.no = no
        if self.no < FIXED_COLNUM:
            self.set_type()
        self.set_width()



class Columns:
    ''' Adjust fixed columns to have a constant width. A fixed value in pixels
        rather than percentage should be used to adjust columns since we cannot
        say if gaps between columns are too large without calculating a text
        width first.
    '''
    def __init__(self):
        self.Success = CONFIG.Success
        self.min_width = 1
        ''' We need to create empty columns at start so that we would not get
            IndexError from columns.Columns.get_width when opening settings
            at welcome screen. '''
        self.reset()
    
    def reset(self):
        self.set_columns()
    
    def get_collimit(self):
        return FIXED_COLNUM + CONFIG.new['columns']['num']
    
    def set_term_num(self, num):
        f = '[MClient] columns.Columns.set_term_num'
        if not 0 < num < 11:
            rep.wrong_input(f, num)
            return
        CONFIG.new['columns']['num'] = num
        mes = _('Set the number of term columns to {}').format(CONFIG.new['columns']['num'])
        Message(f, mes).show_info()
    
    def set_columns(self):
        f = '[MClient] columns.Columns.set_columns'
        if not self.Success:
            rep.cancel(f)
            return
        self.columns = []
        mes = _('Create {} columns').format(self.get_collimit())
        Message(f, mes).show_info()
        for i in range(self.get_collimit()):
            column = Column()
            column.add(i)
            self.columns.append(column)
    
    def get_width(self, colno):
        f = '[MClient] columns.Columns.get_width'
        if not self.Success:
            rep.cancel(f)
            return 0
        try:
            return self.columns[colno].width
        except IndexError:
            rep.wrong_input(f, colno)
            return 0
    
    def get_title(self, colno):
        f = '[MClient] columns.Columns.get_title'
        if not self.Success:
            rep.cancel(f)
            return _('Do not set')
        try:
            return ALL_TYPES.get_title(self.columns[colno].type)
        except IndexError:
            rep.wrong_input(f, colno)
        return _('Do not set')
    
    def get_fixed_types(self):
        f = '[MClient] columns.Columns.get_fixed_types'
        if not self.Success:
            rep.cancel(f)
            return []
        return [column.type for column in self.columns if column.no < FIXED_COLNUM]


ALL_TYPES = AllTypes()
COL_WIDTH = Columns()
