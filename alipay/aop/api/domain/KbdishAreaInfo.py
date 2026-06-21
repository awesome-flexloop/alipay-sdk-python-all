#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishAreaFreeInfo import KbdishAreaFreeInfo
from alipay.aop.api.domain.KbdishTabInfo import KbdishTabInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishAreaInfo(AlipayModel):
    area_free_list: Optional[List[KbdishAreaFreeInfo]] = None
    area_id: Optional[str] = None
    area_name: Optional[str] = None
    area_sort: Optional[str] = None
    create_user: Optional[str] = None
    fee_price: Optional[str] = None
    merchant_id: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    tab_count: Optional[str] = None
    tab_list: Optional[List[KbdishTabInfo]] = None
    update_user: Optional[str] = None
