#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUserExternalTradeInfo(AlipayModel):
    amount: Optional[str] = None
    consume_date: Optional[str] = None
    consume_shop_id: Optional[str] = None
    external_trade_no: Optional[str] = None
