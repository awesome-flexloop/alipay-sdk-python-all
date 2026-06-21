#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreightFlowOrderSupInfo(AlipayModel):
    buyer_cell_phone: Optional[str] = None
    buyer_city: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_province: Optional[str] = None
    deliver_time: Optional[str] = None
    goods_name: Optional[str] = None
    order_time: Optional[str] = None
    receive_time: Optional[str] = None
    seller_card_no: Optional[str] = None
    seller_cell_phone: Optional[str] = None
    seller_city: Optional[str] = None
    seller_name: Optional[str] = None
    seller_out_id: Optional[str] = None
    seller_province: Optional[str] = None
