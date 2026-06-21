#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentRefundItemDTO import RentRefundItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderPayRefundModel(AlipayModel):
    order_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_items: Optional[List[RentRefundItemDTO]] = None
    refund_reason: Optional[str] = None
    trade_no: Optional[str] = None
