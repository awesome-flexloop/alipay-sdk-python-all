#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.InsOpenUserDTO import InsOpenUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcomSubOrderDTO(AlipayModel):
    buy_amount: Optional[str] = None
    gmt_create: Optional[str] = None
    item: Optional[EcomItemDTO] = None
    order_fee: Optional[str] = None
    order_id: Optional[str] = None
    trade_end_time: Optional[str] = None
    watch_man: Optional[InsOpenUserDTO] = None
