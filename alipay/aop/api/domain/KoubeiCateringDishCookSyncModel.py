#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishCookInfo import KbdishCookInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishCookSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    kb_dish_cook: Optional[KbdishCookInfo] = None
    syn_type: Optional[str] = None
