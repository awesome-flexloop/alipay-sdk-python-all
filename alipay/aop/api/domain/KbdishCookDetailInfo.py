#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCookPriceInfo import KbdishCookPriceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCookDetailInfo(AlipayModel):
    catetory_big_id: Optional[str] = None
    catetory_small_id: Optional[str] = None
    cook_id: Optional[str] = None
    dish_id: Optional[str] = None
    flag: Optional[str] = None
    kb_cook_sku_price_list: Optional[List[KbdishCookPriceInfo]] = None
    sort: Optional[str] = None
    status: Optional[str] = None
