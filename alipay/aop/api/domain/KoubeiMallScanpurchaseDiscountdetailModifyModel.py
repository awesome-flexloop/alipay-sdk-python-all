#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallDiscountDetail import MallDiscountDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMallScanpurchaseDiscountdetailModifyModel(AlipayModel):
    buyer_user_id: Optional[str] = None
    discount_details: Optional[List[MallDiscountDetail]] = None
    order_id: Optional[str] = None
    trade_no: Optional[str] = None
