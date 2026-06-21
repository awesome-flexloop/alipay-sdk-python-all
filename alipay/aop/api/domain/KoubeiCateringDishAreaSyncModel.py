#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishAreaInfo import KbdishAreaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishAreaSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    kb_dish_area: Optional[KbdishAreaInfo] = None
    syn_type: Optional[str] = None
