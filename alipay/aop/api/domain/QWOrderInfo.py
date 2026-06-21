#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QWOrderInfo(AlipayModel):
    alipay_user_id: Optional[str] = None
    open_id: Optional[str] = None
    qianwen_mutex_asset_type: Optional[str] = None
    qianwen_order_category: Optional[str] = None
    qianwen_order_pay_amount: Optional[str] = None
    qianwen_order_type: Optional[str] = None
