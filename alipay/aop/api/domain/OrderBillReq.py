#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillFeeItemReq import BillFeeItemReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderBillReq(AlipayModel):
    discount_amount: Optional[str] = None
    fee_item_list: Optional[List[BillFeeItemReq]] = None
    pay_amount: Optional[str] = None
    pay_time: Optional[str] = None
    total_amount: Optional[str] = None
