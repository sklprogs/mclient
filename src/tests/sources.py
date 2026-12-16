#!/usr/bin/python3
# -*- coding: UTF-8 -*-

import w3lib.url

from skl_shared.localize import _
from skl_shared.message.controller import Message, rep
from skl_shared.graphics.root.controller import ROOT
from skl_shared.graphics.debug.controller import DEBUG as shDEBUG
from skl_shared.config import Default, Schema, Local
from skl_shared.paths import Home, PDIR
from skl_shared.time import Timer
from skl_shared.text_file import Read, Write
from skl_shared.launch import Launch
from skl_shared.table import Table
from skl_shared.logic import Text
from skl_shared.list import List, get_text_table

from config import CONFIG

# Search pattern must be lowercased
#SEARCH = 'analyzer'
#SEARCH = 'hello bye'
#SEARCH = 'byte'
#SEARCH = 'account'
#SEARCH = 'constant-voltage welding source'
#SEARCH = 'wine structure'
#SEARCH = 'слово'
#SEARCH = 'word'
#SEARCH = 'pail'
#SEARCH = 'absolute'
#SEARCH = 'bottling'
#SEARCH = 'book'
SEARCH = 'hello'
#SEARCH = 'good'
#SEARCH = 'orderly'
#SEARCH = 'стартап'
URL = f'https://www.multitran.com/m.exe?s={w3lib.url.safe_url_string(SEARCH)}&l1=2&l2=1'
#HTM_FILE = '/home/pete/docs/mclient_tests/multitrancom (saved in browser)/account (2025-10-26).htm'
#HTM_FILE = '/home/pete/docs/mclient_tests/multitrancom (saved in browser)/inundate (2024-04-08).html'

def debug_cells(f, blocks, maxrow=23, maxrows=0):
    if not f:
        f = '[MClient] tests.sources.debug_cells'
    headers = (_('ROW'), _('COL'), _('CELL'), _('BLOCK'), _('TYPE'), _('TEXT')
              ,'IGNORE' ,'SOURCE', 'DIC', 'SUBJ', 'SUBJF', 'SUBJPR', 'SPEECH'
              ,'SPEECHF', 'SPEECHPR', 'TERM')
    rownos = []
    colnos = []
    cellnos = []
    nos = []
    types = []
    texts = []
    sources = []
    dics = []
    subj = []
    subjf = []
    subjpr = []
    speech = []
    speechf = []
    speechpr = []
    terms = []
    ignore = []
    for block in blocks:
        rownos.append(block.rowno)
        colnos.append(block.colno)
        cellnos.append(block.cellno)
        nos.append(block.no)
        types.append(block.type)
        text = block.text.replace('\n', ' ')
        texts.append(f'"{text}"')
        ignore.append(block.Ignore)
        sources.append(block.source)
        dics.append(block.dic)
        subj.append(block.subj)
        subjf.append(block.subjf)
        subjpr.append(block.subjpr)
        speech.append(block.speech)
        speechf.append(block.speechf)
        speechpr.append(block.speechpr)
        term = block.term.replace('\n', ' ')
        terms.append(f'"{term}"')
    mes = Table(headers = headers
               ,iterable = (rownos, colnos, cellnos, nos, types, texts, ignore
                           ,sources, dics, subj, subjf, subjpr, speech, speechf
                           ,speechpr, terms)
               ,maxrow = maxrow, maxrows = maxrows).run()
    return f'{f}:\n{mes}'


def debug_cols(f, blocks, maxrow=23, maxrows=0):
    if not f:
        f = '[MClient] tests.sources.debug_cols'
    headers = (_('ROW #'), _('COL #'), _('CELL #'), _('TEXT'), _('TYPES'), 'URL'
              ,'COL1', 'COL2', 'COL3', 'COL4', 'COL5', 'COL6')
    rowno = []
    colno = []
    cellno = []
    text = []
    types = []
    url = []
    col1 = []
    col2 = []
    col3 = []
    col4 = []
    col5 = []
    col6 = []
    for block in blocks:
        rowno.append(block.rowno)
        colno.append(block.colno)
        cellno.append(block.cellno)
        text.append(block.text)
        types.append(block.type)
        url.append(block.url)
        col1.append(block.col1)
        col2.append(block.col2)
        col3.append(block.col3)
        col4.append(block.col4)
        col5.append(block.col5)
        col6.append(block.col6)
    iterable = [rowno, colno, cellno, text, types, url, col1, col2, col3, col4
               ,col5, col6]
    return Table(headers=headers, iterable=iterable, maxrow=maxrow
                ,maxrows=maxrows).run()



class WrapTable:
    
    def __init__(self):
        self.set_values()
    
    def set_values(self):
        self.Success = True
        self.table = []
        self.rownum = 0
        self.colnum = 0
        self.func = ''
    
    def reset(self, f='', blocks=[]):
        self.set_values()
        self.func = f
        self.blocks = blocks
    
    def set_func(self):
        if not self.func:
            self.func = '[MClient] tests.sources.WrapTable.set_func'
    
    def set_num(self):
        f = '[MClient] tests.sources.WrapTable.set_num'
        if not self.Success:
            rep.cancel(f)
            return
        rownos = [block.rowno for block in self.blocks]
        colnos = [block.colno for block in self.blocks]
        if not rownos or not colnos:
            self.Success = False
            return
        self.rownum = max(rownos) + 1
        self.colnum = max(colnos) + 1
    
    def set_table(self):
        f = '[MClient] tests.sources.WrapTable.set_table'
        if not self.Success:
            rep.cancel(f)
            return
        self.table = get_text_table(self.rownum, self.colnum + 1)
        for block in self.blocks:
            try:
                self.table[block.rowno][block.colno + 1] += f'({block.rowno},{block.colno})' + block.text.replace('\n', ' ')
            except IndexError:
                mes = _('List out of bounds at row #{}, column #{}!')
                mes = mes.format(block.rowno, block.colno)
                Message(f, mes).show_warning()
                return
        for rowno in range(self.rownum):
            self.table[rowno][0] = str(rowno)
    
    def debug(self):
        if not self.Success:
            rep.cancel(self.func)
            return ''
        headers = list(range(self.colnum))
        headers = [str(no) for no in headers]
        headers.insert(0, '#')
        mes = Table(headers = headers, iterable = self.table, maxrow = 32
                   ,maxrows = 200, Transpose=True, ShowGap=False).run()
        return f'{self.func}:\n{mes}'
    
    def run(self):
        self.set_func()
        self.set_num()
        self.set_table()
        return self.debug()



class Wrap:
    
    def _run(self, f, cSource, url=''):
        from cells import Elems as cElems, Cells as cCells
        from view import View as cView, Wrap as cWrap, Phrases
        from subjects import SUBJECTS
        if url:
            blocks = cSource().request(SEARCH, url)
        else:
            blocks = cSource().request(SEARCH)
        ielems = cElems(blocks)
        blocks = ielems.run()
        # Reset subjects before running Omit (getting blocked subjects)
        SUBJECTS.reset(ielems.art_subj)
        blocks = cCells(blocks).run()
        blocks = Phrases(blocks).run()
        blocks = cView(blocks).run()
        iwrap = cWrap(blocks)
        blocks = iwrap.run()
        return debug_cells(f, blocks)
        #return debug_cols(f, blocks)
        #WRAP_TABLE.reset(f, blocks)
        #return WRAP_TABLE.run()
    
    def run_all(self):
        f = '[MClient] tests.sources.Wrap.run_all'
        from manager import Sources as cSource
        return self._run(f, cSource, URL)
    
    def run_mdic(self):
        f = '[MClient] tests.sources.Wrap.run_mdic'
        from sources.mdic.run import Source as cSource
        return self._run(f, cSource)
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.Wrap.run_multitrancom'
        from sources.multitrancom.run import Source as cSource
        return self._run(f, cSource, URL)



class Prioritize:
    
    def run_all(self):
        from manager import SOURCES
        from articles import ARTICLES
        from cells import Elems as cElems, Cells
        from view import Omit, Prioritize as vPrioritize
        blocks = SOURCES.request(SEARCH, URL)
        blocks = cElems(blocks).run()
        cells = Cells(blocks).run()
        ARTICLES.add(SEARCH, URL, cells)
        cells = Omit(cells).run()
        iprior = vPrioritize(cells)
        iprior.run()
        return iprior.debug()
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.Prioritize.run_multitrancom'
        from sources.multitrancom.run import Source as cSource
        from cells import Elems as cElems, Cells as cCells
        from subjects import SUBJECTS
        blocks = cSource().request(SEARCH)
        ielems = cElems(blocks)
        blocks = ielems.run()
        # Reset subjects before running Omit (getting blocked subjects)
        SUBJECTS.reset(ielems.art_subj)
        blocks = cCells(blocks).run()
        return debug_cells(blocks)
    
    def run_mdic(self):
        f = '[MClient] tests.sources.Prioritize.run_mdic'
        from sources.mdic.run import Source as cSource
        from cells import Elems as cElems, Cells as cCells
        from subjects import SUBJECTS
        blocks = cSource().request(SEARCH)
        ielems = cElems(blocks)
        blocks = ielems.run()
        # Reset subjects before running Omit (getting blocked subjects)
        SUBJECTS.reset(ielems.art_subj)
        blocks = cCells(blocks).run()
        return debug_cells(blocks)



class View:
    
    def _run(self, f, cSource, url=''):
        from cells import Elems as cElems, Cells as cCells
        from view import View as cView, Wrap as cWrap, Phrases
        from subjects import SUBJECTS
        if url:
            blocks = cSource().request(SEARCH, url)
        else:
            blocks = cSource().request(SEARCH)
        ielems = cElems(blocks)
        blocks = ielems.run()
        # Reset subjects before running Omit (getting blocked subjects)
        SUBJECTS.reset(ielems.art_subj)
        blocks = cCells(blocks).run()
        blocks = Phrases(blocks).run()
        blocks = cView(blocks).run()
        return debug_cells(f, blocks)
    
    def run_all(self):
        f = '[MClient] tests.sources.View.run_all'
        from manager import SOURCES
        from articles import ARTICLES
        from cells import Elems as cElems, Cells
        from view import Omit, Prioritize as vPrioritize, View as vView
        blocks = SOURCES.request(SEARCH, URL)
        blocks = cElems(blocks).run()
        cells = Cells(blocks).run()
        ARTICLES.add(SEARCH, URL, cells)
        cells = Omit(cells).run()
        cells = vPrioritize(cells).run()
        blocks = vView(cells).run()
        return debug_cells(f, blocks)
    
    def run_stardict(self):
        f = '[MClient] tests.sources.View.run_stardict'
        import logic as lg
        import sources.stardict.cleanup as cu
        import sources.stardict.tags as tg
        import sources.stardict.elems as el
        import cells as cl
        import view as vw
        file = '/home/pete/docs/mclient_tests/stardict/EnRu full cut.txt'
        text = Read(file).get()
        text = cu.CleanUp(text).run()
        blocks = tg.Tags(text).run()
        blocks = el.Elems(blocks).run()
        cells = cl.Cells(blocks).run()
        ARTICLES.add(SEARCH, URL, cells)
        cells = vw.Omit(cells).run()
        cells = vw.Prioritize(cells).run()
        blocks = vw.View(cells).run()
        return debug_cells(f, blocks)
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.View.run_multitrancom'
        from sources.multitrancom.run import Source as cSource
        return self._run(f, cSource, URL)
    
    def run_mdic(self):
        f = '[MClient] tests.sources.View.run_mdic'
        from sources.mdic.run import Source as cSource
        return self._run(f, cSource)
    
    def run_multitrandem(self):
        f = '[MClient] tests.sources.View.run_multitrandem'
        from articles import ARTICLES
        from sources.multitrandem.run import Source as dmSource
        from cells import Elems as dmElems, Cells
        from view import Omit as dmOmit, Prioritize as dmPrioritize, View as dmView
        
        blocks = dmSource().request(SEARCH)
        blocks = dmElems(blocks).run()
        cells = Cells(blocks).run()
        
        ARTICLES.add(SEARCH, URL, cells)
        
        cells = dmOmit(cells).run()
        cells = dmPrioritize(cells).run()
        iview = dmView(cells)
        iview.run()
        return iview.debug()
    
    def run_dsl(self):
        f = '[MClient] tests.sources.View.run_dsl'
        import logic as lg
        import sources.dsl.get as gt
        import sources.dsl.cleanup as cu
        import sources.dsl.tags as tg
        import sources.dsl.elems as el
        import cells as cl
        import view as vw
        
        blocks = []
        
        timer = Timer(f)
        timer.start()
        gt.PATH = Home('mclient').add_config('dics')
        articles = gt.Get(SEARCH).run()
        for article in articles:
            article.code = cu.CleanUp(article.code).run()
            blocks += tg.Tags(article).run()
        blocks = el.Elems(blocks).run()
        cells = cl.Cells(blocks).run()
        
        ARTICLES.add(SEARCH, URL, cells)
        
        cells = vw.Omit(cells).run()
        cells = vw.Prioritize(cells).run()
        iview = vw.View(cells)
        iview.run()
        timer.end()
        return iview.debug()



class Elems:
    
    def run_all(self):
        f = '[MClient] tests.sources.Elems.run_all'
        from manager import SOURCES
        from cells import Elems as cElems
        blocks = SOURCES.request(SEARCH, URL)
        blocks = cElems(blocks).run()
        return debug_cells(f, blocks)
    
    def run_multitrandem(self):
        f = '[MClient] tests.sources.Elems.run_multitrandem'
        import sources.multitrandem.get as gt
        import sources.multitrandem.tags as tg
        import sources.multitrandem.elems as el
        gt.PATH = Home('mclient').add_config('dics')
        iget = gt.Get(SEARCH)
        chunks = iget.run()
        if not chunks:
            chunks = []
        blocks = []
        for i in range(len(chunks)):
            add = tg.Tags(chunks[i], i).run()
            if add:
                blocks += add
        blocks = el.Elems(blocks = blocks
                         ,abbr = None
                         ,langs = gt.ALL_DICS.get_langs()
                         ,search = SEARCH).run()
        return debug_cells(f, blocks)
    
    def run_stardict(self):
        f = '[MClient] tests.sources.Elems.run_stardict'
        from sources.stardict.get import ALL_DICS
        import sources.stardict.cleanup as cu
        import sources.stardict.tags as tg
        from sources.stardict.elems import Elems as mElems
        from cells import Elems as cElems
        mes = []
        articles = ALL_DICS.search(SEARCH)
        blocks = []
        for article in articles:
            article.code = cu.CleanUp(article.code).run()
            blocks += tg.Tags(article).run()
        blocks = mElems(blocks).run()
        blocks = cElems(blocks).run()
        return debug_cells(f, blocks)
    
    def run_stardict_cells(self):
        f = '[MClient] tests.sources.Elems.run_stardict_cells'
        from sources.stardict.cleanup import CleanUp as mCleanUp
        from sources.stardict.tags import Tags as mTags
        from sources.stardict.elems import Elems as mElems
        from cells import Elems as cElems, Cells
        file = '/home/pete/docs/mclient_tests/stardict/English-Russian full dictionary - hello.txt'
        text = Read(file).get()
        text = mCleanUp(text).run()
        blocks = mTags(text).run()
        blocks = mElems(blocks).run()
        blocks = cElems(blocks).run()
        blocks = Cells(blocks).run()
        return debug_cells(f, blocks)
    
    def run_fora(self):
        f = '[MClient] tests.sources.Elems.run_fora'
        from cells import Elems as cElems
        from sources.fora.run import Source
        blocks = Source().request(SEARCH)
        blocks = cElems(blocks).run()
        return debug_cells(f, blocks)
    
    def run_mdic(self):
        f = '[MClient] tests.sources.Elems.run_mdic'
        import sources.mdic.get as gt
        import sources.mdic.elems as el
        import cells as cl
        result = gt.ALL_DICS.search(SEARCH)
        blocks = el.Elems(result).run()
        ielems = cl.Elems(blocks)
        blocks = ielems.run()
        return debug_cells(f, blocks)
    
    def run_mdic_cells(self):
        f = '[MClient] tests.sources.Elems.run_mdic_cells'
        import sources.mdic.get as gt
        import sources.mdic.elems as el
        import cells as cl
        result = gt.ALL_DICS.search(SEARCH)
        blocks = el.Elems(result).run()
        blocks = cl.Elems(blocks).run()
        blocks = cl.Cells(blocks).run()
        return debug_cells(f, blocks)
    
    def run_dsl(self):
        f = '[MClient] tests.sources.Elems.run_dsl'
        import sources.dsl.cleanup as cu
        import sources.dsl.get as gt
        import sources.dsl.tags as tg
        import sources.dsl.elems as el
        blocks = []
        articles = gt.Get(SEARCH).run()
        for article in articles:
            article.code = cu.CleanUp(article.code).run()
            blocks += tg.Tags(article).run()
        blocks = el.Elems(blocks).run()
        return debug_cells(f, blocks)
    
    def run_dsl_cells(self):
        f = '[MClient] tests.sources.Elems.run_dsl_cells'
        from sources.dsl.cleanup import CleanUp
        from sources.dsl.get import Get
        from sources.dsl.tags import Tags
        from sources.dsl.elems import Elems
        from cells import Elems as cElems, Cells
        blocks = []
        articles = Get(SEARCH).run()
        for article in articles:
            article.code = CleanUp(article.code).run()
            blocks += Tags(article).run()
        blocks = Elems(blocks).run()
        blocks = cElems(blocks).run()
        blocks = Cells(blocks).run()
        return debug_cells(f, blocks)
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.Elems.run_multitrancom'
        from sources.multitrancom.get import Get as mtGet
        from sources.multitrancom.cleanup import CleanUp as mtCleanUp
        from sources.multitrancom.tags import Tags as mtTags
        from sources.multitrancom.elems import Elems as mtElems
        code = mtGet(search=SEARCH, url=URL).run()
        code = mtCleanUp(code).run()
        blocks = mtTags(code).run()
        blocks = mtElems(blocks).run()
        return debug_cells(f, blocks)



class Offline:
    
    def run_multitrancom(self):
        import sources.multitrancom.cleanup as cu
        import sources.multitrancom.tags as tg
        import sources.multitrancom.elems as el
        self.htm = Read(HTM_FILE).get()
        self.text = cu.CleanUp(self.htm).run()
        itags = tg.Tags(self.text)
        blocks = itags.run()
        ielems = el.Elems(blocks)
        ielems.run()
        return ielems.debug()



class Subjects:
    
    def __init__(self):
        from subjects import SUBJECTS
        self.report = []
        self.isubj = SUBJECTS
    
    def create(self):
        pairs = {'общ.': 'Общая лексика', 'комп.': 'Компьютеры'
                ,'Майкр.': 'Майкрософт', 'вульг.': 'Вульгаризм'
                ,'разг., сл.': 'Разговорная лексика, Сленг'
                ,'сокр., воен., авиац.': 'Сокращение, Военный термин, Авиация'
                ,'тлф.': 'Телефония', 'устн.': 'Устная речь'
                ,'СМИ.': 'Средства массовой информации'}
        self.isubj.reset(pairs)
        self.report.append(self.isubj.debug())
    
    def expand(self, subj):
        f = '[MClient] tests.sources.Subjects.expand'
        sub = self.isubj.expand(subj)
        self.report.append(f'{f}:\n{sub}')
    
    def is_phrase_blocked(self, subject):
        f = '[MClient] tests.sources.Subjects.is_phrase_blocked'
        if self.isubj.is_phrase_blocked(subject):
            sub = _('Phrase "{}" is blocked').format(subject)
        else:
            sub = _('Phrase "{}" is NOT blocked').format(subject)
        self.report.append(f'{f}:\n{sub}')
    
    def is_phrase_prior(self, subject):
        f = '[MClient] tests.sources.Subjects.is_phrase_prior'
        if self.isubj.is_phrase_prior(subject):
            sub = _('Phrase "{}" is prioritized').format(subject)
        else:
            sub = _('Phrase "{}" is NOT prioritized').format(subject)
        self.report.append(f'{f}:\n{sub}')
    
    def is_blocked(self, subject):
        f = '[MClient] tests.sources.Subjects.is_blocked'
        if self.isubj.is_blocked(subject):
            sub = _('Subject "{}" is blocked').format(subject)
        else:
            sub = _('Subject "{}" is NOT blocked').format(subject)
        self.report.append(f'{f}:\n{sub}')
    
    def is_prioritized(self, subject):
        f = '[MClient] tests.sources.Subjects.is_prioritized'
        if self.isubj.is_prioritized(subject):
            sub = _('Subject "{}" is prioritized').format(subject)
        else:
            sub = _('Subject "{}" is NOT prioritized').format(subject)
        self.report.append(f'{f}:\n{sub}')
    
    def run(self):
        self.create()
        self.is_phrase_blocked('Сленг')
        self.is_phrase_prior('Майкрософт')
        self.is_blocked('разг., сл.')
        self.is_prioritized('общ.')
        self.expand('разг., сл.')
        return '\n\n'.join(self.report)



class CleanUp:
    
    def run_dsl(self):
        f = '[MClient] tests.sources.CleanUp.run_dsl'
        import sources.dsl.get as gt
        import sources.dsl.cleanup as cu
        code = []
        articles = gt.Get(SEARCH).run()
        for article in articles:
            code.append(cu.CleanUp(article.code).run())
        code = '\n\n'.join(code)
        return f + '\n"' + cu.CleanUp(code).run() + '"'



class Get:
    
    def run_local(self):
        mes = []
        mes.append('DSL:')
        mes.append(self.run_dsl())
        mes.append('\n')
        mes.append('Fora:')
        mes.append(self.run_fora())
        mes.append('\n')
        mes.append('MDIC:')
        mes.append(self.run_mdic())
        mes.append('\n')
        mes.append('Multitran (Demo):')
        mes.append(self.run_multitrandem())
        mes.append('\n')
        mes.append('Stardict:')
        mes.append(self.run_stardict())
        mes.append('\n')
        mes = [item for item in mes if item]
        return '\n'.join(mes)
    
    def run_mdic(self):
        from sources.mdic.get import ALL_DICS
        # Search is case-insensitive for MDIC
        result = ALL_DICS.search(SEARCH)
        if result:
            # Useful for debugging only
            return '\n\n'.join(result)
        else:
            return ''
    
    def decode_indexes(self, indexes):
        from sources.fora.get import Index
        iindex = Index('/home/pete/.config/mclient/dics/Fora/dict pl-ru')
        for i in range(len(indexes)):
            indexes[i][0] = iindex.decode(indexes[i][0])
            indexes[i][1] = iindex.decode(indexes[i][1])
        return indexes
    
    def run_fora_many_matches(self):
        from sources.fora.get import ALL_DICS
        articles = []
        # Multiple occurrences of 'aprobować' (and many others) in 'dict pl-ru'
        indexes = [['JbY', '8'], ['JcV', 'BK'], ['Jdg', 'BA']]
        indexes = self.decode_indexes(indexes)
        for index in indexes:
            for ifora in ALL_DICS.dics:
                article = ifora.dic.get(index)
                if article:
                    articles.append(article)
        return '\n\n'.join(articles)
    
    def run_fora(self):
        from sources.fora.get import ALL_DICS
        mes = []
        articles = ALL_DICS.search(SEARCH)
        for article in articles:
            sub = _('Pattern: "{}"').format(article.search)
            mes.append(sub)
            sub = _('Dictionary: "{}"').format(article.dic)
            mes.append(sub)
            sub = _('Format: "{}"').format(article.format)
            mes.append(sub)
            sub = _('Article:')
            mes.append(sub)
            mes.append(article.code)
        return '\n'.join(mes)
    
    def run_dsl(self):
        from sources.dsl.get import Get as mGet
        iget = mGet(SEARCH)
        iget.run()
        return iget.debug()
    
    def run_multitrandem(self):
        f = '[MClient] tests.sources.Get.run_multitrandem'
        from sources.multitrandem.get import CODING, Get as mGet
        result = mGet(SEARCH).run()
        if not result:
            rep.empty(f)
            return
        for i in range(len(result)):
            result[i] = result[i].decode(CODING)
        return str(result)
    
    def export_multitrancom(self):
        f = '[MClient] tests.sources.Get.export_multitrancom'
        import sources.multitrancom.get as gt
        timer = Timer(f)
        timer.start()
        result = gt.Get(search=SEARCH, url=URL).run()
        timer.end()
        filename = f'{search} ({Time().get_date()}).html'
        file = Home().add('docs', 'mclient_tests'
                         ,'multitrancom (saved with Get.get)', filename)
        Write(file).write(result)
        Launch(file).launch_default()
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.Get.run_multitrancom'
        import sources.multitrancom.get as gt
        import sources.multitrancom.cleanup as cu
        code = gt.Get(search=SEARCH, url=URL).run()
        return cu.CleanUp(code).run()
    
    def run_stardict(self):
        from sources.stardict.get import ALL_DICS
        mes = []
        articles = ALL_DICS.search(SEARCH)
        for article in articles:
            sub = _('Pattern: "{}"').format(article.search)
            mes.append(sub)
            sub = _('Dictionary: "{}"').format(article.dic)
            mes.append(sub)
            sub = _('Article:')
            mes.append(sub)
            mes.append(article.code)
        return '\n'.join(mes)
    
    def get_stardict_by_pos(self):
        from sources.stardict.get import StarDict
        istar = StarDict('/home/pete/.config/mclient/dics/example.ifo')
        istar.load()
        # absolute
        return istar.get_dict_data(50702415, 66)



class Tags:
    
    def run_fora_stardictx(self):
        f = '[MClient] tests.sources.Tags.run_fora_stardictx'
        import sources.fora.get as gt
        import sources.stardict.cleanup as cu
        import sources.stardict.tags as tg
        articles = gt.ALL_DICS.search(SEARCH)
        if not articles:
            rep.empty(f)
            return
        article = articles[0]
        article.code = cu.CleanUp(article.code).run()
        itags = tg.Tags(article)
        itags.run()
        return itags.debug()
    
    def run_fora_dsl(self):
        f = '[MClient] tests.sources.Tags.run_fora_dsl'
        import sources.fora.get as gt
        import sources.dsl.cleanup as cu
        import sources.fora.dsl.tags as tg
        articles = gt.ALL_DICS.search(SEARCH)
        if not articles:
            rep.empty(f)
            return
        article = articles[0]
        article.code = cu.CleanUp(article.code).run()
        itags = tg.Tags(article)
        itags.run()
        return itags.debug()
    
    def run_multitrandem(self):
        f = '[MClient] tests.sources.Tags.run_multitrandem'
        from manager import SOURCES
        import sources.multitrandem.get as gt
        import sources.multitrandem.tags as tg
        chunks = gt.Get(SEARCH).run()
        if not chunks:
            chunks = []
        tags = []
        blocks = []
        itags = None
        for i in range(len(chunks)):
            itags = tg.Tags(chunks[i], i)
            blocks += itags.run()
            tags += itags.tags
        if itags is None:
            return
        itags.tags = tags
        itags.blocks = blocks
        return itags.debug()
    
    def run_dsl(self):
        import sources.dsl.get as gt
        import sources.dsl.cleanup as cu
        import sources.dsl.tags as tg
        articles = gt.Get(SEARCH).run()
        debug = []
        for article in articles:
            article.code = cu.CleanUp(article.code).run()
            itags = tg.Tags(article)
            itags.run()
            debug.append(itags.debug())
        return '\n\n'.join(debug)
    
    def analyze_tag(self):
        import sources.multitrancom.tags as tg
        #tag = '<tr><td class="subj" width="1"><a href="https://www.multitran.com/m.exe?a=110&amp;l1=2&amp;l2=1&amp;s=%D1%82%D1%80%D0%BE%D1%81&amp;sc=371" title="Автоматика">автомат.'
        #tag = '''<tr><td class="subj" width="1"><a href="https://www.multitran.com/m.exe?a=110&amp;l1=2&amp;l2=1&amp;s=%D1%82%D1%80%D0%BE%D1%81&amp;sc=0" title="Общая лексика">общ.'''
        tag = '<tr><td class="subj" width="1"><a href="https://www.multitran.com/m.exe?a=110&amp;l1=2&amp;l2=1&amp;s=%D1%82%D1%80%D0%BE%D1%81&amp;sc=134" title="Электроника">эл.'
        itag = tg.AnalyzeTag(tag)
        itag.run()
        itag.debug()
    
    def run_stardict(self):
        from sources.stardict.get import ALL_DICS
        import sources.stardict.cleanup as cu
        import sources.stardict.tags as tg
        mes = []
        articles = ALL_DICS.search(SEARCH)
        debug = []
        for article in articles:
            article.code = cu.CleanUp(article.code).run()
            itags = tg.Tags(article)
            itags.run()
            debug.append(itags.debug())
        return '\n\n'.join(debug)
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.Tags.run_multitrancom'
        import sources.multitrancom.get as gt
        import sources.multitrancom.cleanup as cu
        import sources.multitrancom.tags as tg
        import sources.multitrancom.elems as el
        code = gt.Get(search=SEARCH, url=URL).run()
        code = cu.CleanUp(code).run()
        itags = tg.Tags(code)
        itags.run()
        return itags.debug()



class Source:
    
    def run_all(self):
        from manager import SOURCES
        from cells import Elems as cElems, Cells
        blocks = SOURCES.request(SEARCH, URL)
        blocks = cElems(blocks).run()
        icells = Cells(blocks)
        icells.run()
        return icells.debug()
    
    def run_fora(self):
        from cells import Elems as cElems
        from sources.fora.run import Source
        blocks = Source().request(SEARCH)
        ielems = cElems(blocks)
        ielems.run()
        return ielems.debug()
    
    def run_multitrandem(self):
        from cells import Elems as dmElems
        from sources.multitrandem.run import Source as dmSource
        blocks = dmSource().request(SEARCH)
        ielems = dmElems(blocks)
        ielems.run()
        return ielems.debug()
    
    def run_stardict(self):
        from cells import Elems as cElems
        from sources.stardict.run import Source as mSource
        blocks = mSource().request(SEARCH)
        ielems = cElems(blocks)
        ielems.run()
        return ielems.debug()
    
    def run_mdic(self):
        f = '[MClient] tests.sources.Source.run_mdic'
        from cells import Elems as cElems, Cells
        from sources.mdic.run import Source as mSource
        blocks = mSource().request(SEARCH)
        blocks = cElems(blocks).run()
        icells = Cells(blocks)
        blocks = icells.run()
        return debug_cells(f, blocks)
    
    def run_dsl(self):
        from cells import Elems as dElems
        from sources.dsl.run import Source as dSource
        blocks = dSource().request(SEARCH)
        ielems = dElems(blocks)
        ielems.run()
        return ielems.debug()
    
    def run_multitrancom(self):
        f = '[MClient] tests.sources.Source.run_multitrancom'
        from cells import Elems as cElems, Cells
        from sources.multitrancom.run import Source as mSource
        blocks = mSource().request(url=URL, search=SEARCH)
        blocks = cElems(blocks).run()
        blocks = Cells(blocks).run()
        return debug_cells(f, blocks)



class Commands:
    
    def get_all_subjects(self):
        import sources.multitrancom.subjects as sj
        return sj.objs.get_subjects().dump()
    
    def run_suggest(self):
        import suggest.controller as sg
        lst = []
        for i in range(20):
            lst.append(f'item {i+1}')
        isuggest = sg.Suggest()
        isuggest.fill(lst)
        isuggest.go_end()
        isuggest.set_width(96)
        return isuggest
    
    def get_priority(self):
        f = '[MClient] tests.sources.Commands.get_priority'
        from manager import SOURCES
        from articles import ARTICLES
        from subjects import SUBJECTS
        #NOTE: the article must comprise example subjects to be expanded
        search = 'code'
        url = 'https://www.multitran.com/m.exe?s=code&l1=2&l2=1&SHL=2'
        cells = SOURCES.request(search=search, url=url)
        ARTICLES.add(search=search, url=url, cells=cells)
        mes = []
        sub = f'{f}:'
        mes.append(sub)
        mes.append(_('Prioritized subjects:'))
        sub = '; '.join(CONFIG.new['subjects']['prioritized'])
        mes.append(sub)
        mes.append('')
        subject = 'тест., ИТ., Gruzovik, прогр.'
        sub = _('Subject: "{}"').format(subject)
        mes.append(sub)
        priority = SUBJECTS.get_priority(subject)
        sub = _('Highest priority (ascending order): {}').format(priority)
        mes.append(sub)
        mes.append('')
        sub = _('Details:')
        mes.append(sub)
        priorities = []
        parts = subject.split(', ')
        for part in parts:
            priorities.append(isubj.get_priority(part))
        parts = [f'"{part}"' for part in parts]
        sub = Table(headers = (_('SUBJECT'), _('PRIORITY'))
                   ,iterable = [parts, priorities]).run()
        mes.append(sub)
        return '\n'.join(mes)
    
    def run_article_subjects(self):
        f = '[MClient] tests.sources.Commands.run_article_subjects'
        from manager import SOURCES
        from articles import ARTICLES
        search = 'set'
        # SHL should correspond to locale
        url = 'https://www.multitran.com/m.exe?s=set&l1=2&l2=1'
        cells = SOURCES.request(search=search, url=url)
        ARTICLES.add(search=search, url=url, cells=cells)
        subjects = ARTICLES.get_subjects()
        if not subjects:
            rep.empty(f)
            return
        shorts = []
        fulls = []
        for short in subjects:
            shorts.append(short)
            fulls.append(subjects[short])
        mes = Table(headers = (_('SHORT'), _('FULL'))
                   ,iterable = [shorts, fulls]
                   ,maxrow = 70).run()
        return mes
    
    def run_prior(self):
        import config as cf
        import mclient as mc
        return mc.Priorities()
    
    def run_prior_contr(self):
        import prior_block.priorities.controller as pr
        iprior = pr.Priorities()
        dic1 = {'Общая лексика': {}, 'Компьютеры': {'Компьютеры': {}, 'Майкрософт': {}, 'Программирование': {}, 'Информатика': {}}}
        iprior.fill(dic1, dic1)
        iprior.show()
        return iprior
    
    def run_popup(self):
        import popup.controller as pp
        ipopup = pp.Popup()
        file = PDIR.add('..', 'resources', 'third parties.txt')
        text = Read(file).get()
        text = Text(text, True).delete_line_breaks() * 10
        ipopup.fill(text)
        return ipopup
    
    def run_font_limits(self):
        f = '[MClient] tests.sources.Commands.run_font_limits'
        from font_limits.controller import FontLimits
        from skl_shared.time import Timer
        text = 'Раз, два, три, четыре, пять - вышел зайчик погулять'
        ilimits = FontLimits(family = CONFIG.new['terms']['font']['family']
                            ,size = CONFIG.new['terms']['font']['size']
                            ,Bold = False
                            ,Italic = False)
        timer = Timer(f)
        timer.start()
        ilimits.set_text(text)
        ilimits.get_space()
        timer.end()
    
    def run_save(self):
        import save.controller as sv
        return sv.Save()
    
    def run_settings(self):
        import settings.controller as st
        return st.Settings()
    
    def run_history(self):
        import mclient as mc
        ihis = mc.History()
        ihis.add()
        ihis.add()
        ihis.add()
        ihis.add()
        return ihis
    
    def run_welcome(self):
        import mclient as mc
        iwelcome = mc.Welcome(mc.About().get_product())
        iwelcome.reset()
        return iwelcome
    
    def run_history_contr(self):
        import history.controller as hs
        ihis = hs.History()
        table = [['1', _('Russian'), _('English'), 'start']
                ,['2', _('Russian'), _('English'), 'hello']
                ,['3', _('English'), _('Russian'), 'bye']
                ,['4', _('English'), _('Russian'), 'fourth']
                ,['5', _('English'), _('Russian'), 'fifth']]
        ihis.fill_model(table)
        # The model is updated entirely each time, but still this is fast
        count = 0
        for i in range(100):
            count += 1
            ihis.add_row(str(count), 'Main', _('English'), _('Russian'), 'start')
            count += 1
            ihis.add_row(str(count), 'Main', _('Russian'), _('English'), 'hello')
            count += 1
            ihis.add_row(str(count), 'Main', _('French'), _('Esperanto'), 'bye')
            count += 1
            ihis.add_row(str(count), 'Main', _('English'), _('Russian'), 'end')
        return ihis
    
    def run_symbols(self):
        import symbols.controller as sm
        sym = sm.Symbols()
        sym.show()
    
    def get_column_width(self):
        f = '[MClient] tests.sources.Commands.get_column_width'
        import logic as lg
        #CONFIG.new['columns']['num'] = 0
        mes = f'"{lg.com.get_column_width()}%"'
        Message(f, mes).show_debug()
    
    def check_width(self):
        import mclient as mc
        file = '/home/pete/tmp/frame rate.htm'
        #file = '/tmp/f.htm'
        code = Read(file).get()
        mc.objs.get_webframe().fill(code)
        mc.objs.webframe.show()
    
    def get_modified_subjects(self):
        f = '[MClient] tests.sources.Commands.get_modified_subjects'
        import sources.multitrancom.subjects as sj
        titles = []
        for key in sj.SUBJECTS.keys():
            if sj.SUBJECTS[key]['Modified']:
                titles.append(sj.SUBJECTS[key]['ru']['title'])
        titles.sort()
        mes = '\n'.join(titles)
        shDEBUG.reset(f, mes)
        shDEBUG.show()
    
    def run_speech(self):
        import sources.multitrancom.speech as sp
        # ru_RU locale is required
        short = 'прил.'
        full = sp.objs.get_speech().find(short)
        mes = f'"{short}" -> "{full}"'
        return mes
    
    def show_about(self):
        from mclient import About
        About().show()
    
    def get_nonpairs(self):
        ''' Get languages that are not supported by multitran.com for
            both directions.
        '''
        f = '[MClient] tests.sources.Commands.get_nonpairs'
        import sources.multitrancom.pairs as pairs
        lst = []
        for lang in pairs.LANGS:
            pairs1 = pairs.objs.get_pairs().get_pairs1(lang)
            pairs2 = pairs.objs.get_pairs().get_pairs2(lang)
            if not pairs1:
                pairs1 = []
            if not pairs2:
                pairs2 = []
            if pairs1 != pairs2:
                for xlang in pairs1:
                    if xlang not in pairs2:
                        lst.append(f'{xlang}-{lang}')
                for xlang in pairs2:
                    if xlang not in pairs1:
                        lst.append(f'{lang}-{xlang}')
        lst = list(set(lst))
        lst.sort()
        mes = _('The following pairs are not supported:\n{}')
        mes = mes.format(lst)
        Message(f, mes).show_info()
    
    def compare_elems(self):
        f = '[MClient] tests.sources.Commands.compare_elems'
        import sources.multitran.elems as el
        data1 = []
        data2 = []
        # Create blocks
        #1 #1
        block = list(Block().dump())
        block[2] = 'Общая лексика' # DIC
        block[30] = 'общ.'         # DICF
        block[7] = 'term'          # TYPE
        block[8] = 'hello'         # TEXT
        data1.append(block)
        #1 #2
        block = list(Block().dump())
        block[2] = 'Общая лексика' # DIC
        block[30] = 'общ.'         # DICF
        block[7] = 'comment'       # TYPE
        block[8] = 'yes'           # TEXT
        data1.append(block)
        #1 #3
        block = list(Block().dump())
        block[2] = 'Общая лексика' # DIC
        block[30] = 'общ.'         # DICF
        block[7] = 'term'          # TYPE
        block[8] = 'goodbye'       # TEXT
        data1.append(block)
        #2 #1
        block = list(Block().dump())
        block[2] = 'Общая лексика' # DIC
        block[30] = 'общ.'         # DICF
        block[7] = 'term'          # TYPE
        block[8] = 'goodbye'       # TEXT
        data2.append(block)
        #2 #2
        block = list(Block().dump())
        block[2] = 'Физиология'    # DIC
        block[30] = 'физиол.'      # DICF
        block[7] = 'comment'       # TYPE
        block[8] = 'yes'           # TEXT
        data2.append(block)
        #2 #3
        block = list(Block().dump())
        block[2] = 'Общая лексика' # DIC
        block[30] = 'общ.'         # DICF
        block[7] = 'term'          # TYPE
        block[8] = 'hello'         # TEXT
        data2.append(block)
        # Compare
        data = el.Elems(data1, data2).run()
        data = [str(item) for item in data]
        shDEBUG.reset(f, '\n'.join(data))
        shDEBUG.show()
    
    def request(self):
        from manager import SOURCES
        f = '[MClient] tests.sources.Commands.request'
        source = _('Multitran')
        pair = 'DEU <=> RUS'
        search = 'ernährung'
        mes = _('Source: "{}"; pair: "{}"; search: "{}"')
        mes = mes.format(source, pair, search)
        SOURCES.set(source)
        SOURCES.set_pair(pair)
        Message(f, mes).show_info()
        data = SOURCES.request(search=search, url='')
        if not data:
            rep.empty(f)
            return
        shDEBUG.reset(f, data)
        shDEBUG.show()
    
    def get_url(self):
        from manager import SOURCES
        f = '[MClient] tests.sources.Commands.get_url'
        source = 'multitran.com'
        pair = 'RUS <=> XAL'
        search = 'До свидания!'
        mes = 'Source: "{}"; pair: "{}"; search: "{}"'
        mes = mes.format(source, pair, search)
        SOURCES.set(source)
        SOURCES.set_pair(pair)
        Message(f, mes).show_info()
        SOURCES.get_url(search)
    
    def suggest(self):
        from manager import SOURCES
        f = '[MClient] tests.sources.Commands.suggest'
        source = 'multitran.com'
        pair = 'DEU <=> RUS'
        search = 'Scheiße'
        mes = 'Source: "{}"; pair: "{}"; search: "{}"'
        mes = mes.format(source, pair, search)
        SOURCES.set(source)
        SOURCES.set_pair(pair)
        Message(f, mes).show_info()
        lg.com.suggest(search)
    
    def _set_timeout(self, module, source, timeout):
        from manager import SOURCES
        f = '[MClient] tests.sources.Commands._set_timeout'
        SOURCES.set(source)
        SOURCES.set_timeout(timeout)
        mes = _('Source: {}; timeout: {}').format(source, module.TIMEOUT)
        Message(f, mes).show_debug()
    
    def set_timeout(self):
        import sources.multitrancom.get as mc
        import sources.stardict.get as sd
        self._set_timeout(module=sd, source=_('Offline'), timeout=1)
        self._set_timeout(module=mc, source=_('Multitran'), timeout=2)
        self._set_timeout(module=mc, source='multitran.com', timeout=3)
    
    def count_valid(self):
        from manager import SOURCES
        f = '[MClient] tests.sources.Commands.count_valid'
        source = _('Offline')
        SOURCES.set(source)
        result = SOURCES.count_valid()
        mes = _('Source: {}; accessibility: {}').format(source, result)
        Message(f, mes).show_debug()
        source = 'multitran.com'
        SOURCES.set(source)
        result = SOURCES.count_valid()
        mes = _('Source: {}; accessibility: {}').format(source, result)
        Message(f, mes).show_debug()
    
    def welcome(self):
        import logic as lg
        f = '[MClient] tests.sources.Commands.welcome'
        file_w = '/tmp/test.html'
        code = lg.Welcome().run()
        if code:
            Write(file_w).write(code)
            Launch(file_w).launch_default()
        else:
            rep.empty(f)
    
    def set_pair(self):
        from manager import SOURCES
        f = '[MClient] tests.sources.Commands.set_pair'
        import sources.multitrancom.get
        pair = 'RUS <=> XAL'
        source = 'multitran.com'
        SOURCES.set(source)
        SOURCES.set_pair(pair)
        mes = f'{source}: {sources.multitrancom.get.PAIR}'
        Message(f, mes).show_debug()
        SOURCES.set(_('Multitran'))
        SOURCES.set_pair('XAL <=> RUS')
        mes = 'multitrancom: {}'.format(sources.multitrancom.get.PAIR)
        Message(f, mes).show_debug()



class Suggest:
    
    def run_all(self):
        #NOTE: Source-blocking is app-based; here all sources are enabled
        results = [self.run_multitrancom(), self.run_dsl(), self.run_stardict()
                  ,self.run_fora(), self.run_mdic(), self.run_multitrandem()]
        results = [sub for sub in results if sub]
        results = List(results).join_sublists()
        results = sorted(set(results))
        results = [f'"{item}"' for item in results]
        return '\n'.join(results)
    
    def run_dsl(self):
        from sources.dsl.run import Source as dsSource
        return dsSource().suggest(SEARCH)
    
    def run_stardict(self):
        from sources.stardict.run import Source as sdSource
        return sdSource().suggest(SEARCH)
    
    def run_multitrancom(self):
        from sources.multitrancom.run import Source as mcSource
        return mcSource().suggest(SEARCH)
    
    def run_multitrandem(self):
        from sources.multitrandem.run import Source as dmSource
        return dmSource().suggest(SEARCH)
    
    def run_fora(self):
        from sources.fora.run import Source as frSource
        return frSource().suggest(SEARCH)
    
    def run_mdic(self):
        from sources.mdic.run import Source as mdSource
        return mdSource().suggest(SEARCH)


com = Commands()
WRAP_TABLE = WrapTable()
