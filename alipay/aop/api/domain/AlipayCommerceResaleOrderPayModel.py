#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ResalePayInfoVO import ResalePayInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceResaleOrderPayModel(AlipayModel):
    open_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_pay_id: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_amount_type: Optional[str] = None
    pay_memo: Optional[str] = None
    pay_scene_items: Optional[List[ResalePayInfoVO]] = None
    pay_tool: Optional[str] = None
    pay_type: Optional[str] = None
    user_id: Optional[str] = None
