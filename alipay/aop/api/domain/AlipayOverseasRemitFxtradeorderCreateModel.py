#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitFxtradeorderCreateModel(AlipayModel):
    bc_remit_id: Optional[str] = None
    currency_pair: Optional[str] = None
    extend_info: Optional[str] = None
    fx_trade_order_id: Optional[str] = None
    fx_trade_side: Optional[str] = None
    receiver_mid: Optional[str] = None
    sender_mid: Optional[str] = None
    trans_amount: Optional[Money] = None
