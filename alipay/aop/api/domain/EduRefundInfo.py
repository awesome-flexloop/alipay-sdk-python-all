#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduRefundInfo(AlipayModel):
    fund_change: Optional[str] = None
    isv_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_detail_item_list: Optional[str] = None
    refund_reason: Optional[str] = None
