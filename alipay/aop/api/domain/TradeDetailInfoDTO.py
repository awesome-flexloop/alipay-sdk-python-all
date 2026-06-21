#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeDetailInfoDTO(AlipayModel):
    gmt_occur: Optional[str] = None
    order_amount: Optional[str] = None
    partner_trade_no: Optional[str] = None
    trade_mode: Optional[str] = None
    trade_platform: Optional[str] = None
    trade_title: Optional[str] = None
    trans_in_amount: Optional[str] = None
    trans_in_unique_id: Optional[str] = None
    user_identity: Optional[str] = None
