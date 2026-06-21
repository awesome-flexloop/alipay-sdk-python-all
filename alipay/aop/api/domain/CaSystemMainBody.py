#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DateTabs import DateTabs
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSystemMainBody(AlipayModel):
    date_tabs: Optional[DateTabs] = None
    key_word: Optional[str] = None
    key_word_type: Optional[str] = None
    kw_index: Optional[str] = None
    kw_shift_x: Optional[str] = None
    kw_shift_y: Optional[str] = None
    main_body_model: Optional[str] = None
    pos_page: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
