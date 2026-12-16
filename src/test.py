#!/usr/bin/python3
# -*- coding: UTF-8 -*-

from skl_shared.localize import _
from skl_shared.message.controller import Message, rep
from skl_shared.graphics.root.controller import ROOT
from skl_shared.graphics.debug.controller import DEBUG as shDEBUG

from tests.sources import Get
''' tests.dump.shared: ALL_DICS and Source are reassigned with every Dump class,
    so import it only once here and comment out all others.
'''
#from tests.dump.dsl import Dump as DumpDsl
#from tests.dump.stardict import Dump as DumpStardict
#from tests.dump.fora import Dump as DumpFora
from tests.sources import Tags
from tests.sources import Elems
from tests.sources import View
from tests.sources import Wrap
from tests.sources import Prioritize
from tests.sources import Source
from tests.sources import Suggest
#from tests.speech import Speech


if __name__ == '__main__':
    f = '[MClient] test.__main__'
    ROOT.get_root()
    ''' #NOTE: Putting QMainWindow.show() or QWidget.show() (without
        explicitly invoking QMainWindow in __main__) in a separate procedure,
        e.g. com.run_welcome, will cause an infinite loop.
    '''
    #mes = Speech().run_all()
    #mes = com.get_all_subjects()
    #mes = Subjects().run()
    #mes = CleanUp().run_dsl()
    #mes = Get().run_local()
    #mes = Get().run_dsl()
    #mes = Get().run_fora()
    #mes = Get().run_fora_many_matches()
    #mes = Get().run_mdic()
    #mes = Get().run_multitrancom()
    #mes = Get().run_multitrandem()
    #mes = Get().run_stardict()
    #mes = DumpDsl().run()
    #mes = DumpStardict().run()
    #mes = DumpFora().run()
    #mes = Tags().run_dsl()
    #mes = Tags().run_stardict()
    #mes = Tags().run_fora_dsl()
    #mes = Tags().run_fora_stardictx()
    #mes = Tags().run_multitrancom()
    #mes = Tags().run_multitrandem()
    #mes = Tags().run_stardict()
    #mes = Elems().run_all()
    #mes = Elems().run_dsl()
    #mes = Elems().run_dsl_cells()
    #mes = Elems().run_mdic()
    #mes = Elems().run_mdic_cells()
    #mes = Elems().run_stardict()
    #mes = Elems().run_stardict_cells()
    #mes = Elems().run_fora()
    #mes = Elems().run_multitrandem()
    #mes = Elems().run_multitrancom()
    #mes = Prioritize().run_all()
    #mes = Prioritize().run_mdic()
    #mes = Prioritize().run_multitrancom()
    #mes = View().run_all()
    #mes = View().run_dsl()
    #mes = View().run_stardict()
    #mes = View().run_multitrancom()
    #mes = View().run_multitrandem()
    #mes = View().run_mdic()
    mes = Wrap().run_all()
    #mes = Wrap().run_multitrancom()
    #mes = Wrap().run_mdic()
    #mes = Source().run_all()
    #mes = Source().run_dsl()
    #mes = Source().run_fora()
    #mes = Source().run_mdic()
    #mes = Source().run_multitrancom()
    #mes = Source().run_multitrandem()
    #mes = Source().run_stardict()
    #mes = Suggest().run_all()
    # Suggest:
    # multitrancom - OK
    # StarDict - OK
    # DSL - OK
    # Fora - OK
    # MDIC - OK
    #mes = Suggest().run_multitrancom()
    #mes = Suggest().run_multitrandem()
    #mes = Suggest().run_stardict()
    #mes = Suggest().run_dsl()
    #mes = Suggest().run_fora()
    #mes = Suggest().run_mdic()
    if isinstance(mes, list):
        mes = '\n'.join(mes)
    shDEBUG.reset(f, mes)
    shDEBUG.show()
    # This MUST be on a separate line, the widget will not be shown otherwise
    #idebug.show()
    #mes = com.run_speech()
    #Message(f, mes, True).show_debug()
    #isuggest = com.run_suggest()
    #isuggest.show()

    # Priorities
    #iprior = com.run_prior()
    #iprior.show()

    # Priorities (from the controller)
    #iprior = com.run_prior_contr()
    #iprior.show()

    '''
    # Popup
    ipopup = com.run_popup()
    ipopup.show()
    '''
    '''
    isave = com.run_save()
    isave.show()
    '''
    '''
    # Settings
    isettings = com.run_settings()
    isettings.show()
    '''
    '''
    # History
    ihis = com.run_history()
    ihis.show()
    '''
    '''
    # History (history.controller)
    ihis = com.run_history_contr()
    ihis.show()
    '''

    # Welcome
    #iwelcome = com.run_welcome()
    #iwelcome.show()

    mes = _('Goodbye!')
    Message(f, mes).show_debug()
    ROOT.end()
