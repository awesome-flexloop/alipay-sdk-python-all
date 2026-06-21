#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCreditPayConsultModel(AlipayModel):
    buyer_credit_source: Optional[str] = None
    credit_scene: Optional[str] = None
    merchant_credit_source: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_buyer_id: Optional[str] = None
    trade_seller_id: Optional[str] = None
