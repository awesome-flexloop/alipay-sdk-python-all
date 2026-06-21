#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SaleActivityInfo import SaleActivityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrderCreateModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    ch_info: Optional[str] = None
    mini_trace_info: Optional[str] = None
    out_order_no: Optional[str] = None
    promo_trace_info: Optional[str] = None
    sale_activity_info_list: Optional[List[SaleActivityInfo]] = None
    total_amount: Optional[str] = None
