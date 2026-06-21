#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EtravelHotelSupplyPriceDTO import EtravelHotelSupplyPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelOrderRefundModel(AlipayModel):
    alipay_hotel_order_id: Optional[str] = None
    open_id: Optional[str] = None
    outer_order_id: Optional[str] = None
    reason: Optional[str] = None
    refund_amount: Optional[EtravelHotelSupplyPriceDTO] = None
    refund_bill_no: Optional[str] = None
