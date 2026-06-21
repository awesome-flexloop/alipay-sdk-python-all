#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceResaleOrderSignModel(AlipayModel):
    callback_url: Optional[str] = None
    open_id: Optional[str] = None
    out_order_id: Optional[str] = None
    sign_pay_type: Optional[str] = None
    user_id: Optional[str] = None
