#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishVirtualDishSimplifyInfo import KbdishVirtualDishSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishVirtualCatetorySimplifyInfo(AlipayModel):
    catetory_name: Optional[str] = None
    catetory_sort: Optional[str] = None
    dish_list: Optional[List[KbdishVirtualDishSimplifyInfo]] = None
    out_shop_ids: Optional[str] = None
    period_type: Optional[str] = None
    period_value: Optional[str] = None
    time_ranges: Optional[str] = None
