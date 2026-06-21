#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishInfo import KbdishInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    kb_dish_info: Optional[KbdishInfo] = None
    syn_type: Optional[str] = None
