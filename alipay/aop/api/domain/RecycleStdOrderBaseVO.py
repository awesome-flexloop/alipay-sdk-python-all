#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleAssessProductVO import RecycleAssessProductVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleStdOrderBaseVO(AlipayModel):
    assess_max_amount: Optional[str] = None
    assess_min_amount: Optional[str] = None
    assess_price_type: Optional[str] = None
    assess_products: Optional[List[RecycleAssessProductVO]] = None
    merchant_order_no: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_memo: Optional[str] = None
    order_modify_time: Optional[str] = None
    order_status: Optional[str] = None
    order_title: Optional[str] = None
    recycle_category: Optional[str] = None
    user_total_amount: Optional[str] = None
