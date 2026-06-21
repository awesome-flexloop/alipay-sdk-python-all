#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishDictionary import KbdishDictionary
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishDictionarySyncModel(AlipayModel):
    biz_type: Optional[str] = None
    kb_dish_dictionary: Optional[KbdishDictionary] = None
    syn_type: Optional[str] = None
