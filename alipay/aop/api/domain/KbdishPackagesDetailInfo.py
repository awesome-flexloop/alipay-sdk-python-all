#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishPackagesDetailInfo(AlipayModel):
    detail_count: Optional[str] = None
    detail_is_select: Optional[str] = None
    detail_member_price: Optional[str] = None
    detail_sell_price: Optional[str] = None
    detail_sku_id: Optional[str] = None
    detail_sort: Optional[str] = None
    detail_type: Optional[str] = None
    group_id: Optional[str] = None
    packages_sku_id: Optional[str] = None
