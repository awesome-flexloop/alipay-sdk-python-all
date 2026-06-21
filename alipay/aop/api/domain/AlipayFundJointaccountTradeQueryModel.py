#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountTradeQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    member_id: Optional[str] = None
    member_open_id: Optional[str] = None
    platform_order_id: Optional[str] = None
    product_code: Optional[str] = None
    trade_no: Optional[str] = None
