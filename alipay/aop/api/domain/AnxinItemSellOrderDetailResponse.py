#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnxinItemSellOrderDetailResponse(AlipayModel):
    buyer_open_id: Optional[str] = None
    buyer_user_id: Optional[str] = None
    card_no: Optional[str] = None
    create_time: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    out_trade_no: Optional[str] = None
    receipt_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    trade_no: Optional[str] = None
