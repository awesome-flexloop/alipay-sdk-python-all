#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SealTabsVO(AlipayModel):
    file_id: Optional[str] = None
    global_key_word: Optional[str] = None
    keyword: Optional[str] = None
    kw_index: Optional[str] = None
    page_number: Optional[str] = None
    seal_type: Optional[str] = None
    tab_type: Optional[str] = None
    text_tab_value: Optional[str] = None
    x_position: Optional[str] = None
    y_position: Optional[str] = None
