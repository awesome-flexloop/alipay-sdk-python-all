#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardExpandOrderInfo(AlipayModel):
    card_expand_order_id: Optional[str] = None
    card_expand_order_status: Optional[str] = None
    card_id: Optional[str] = None
    customer_confirm_timeout: Optional[str] = None
    expand_expire_date: Optional[str] = None
    expand_reason: Optional[str] = None
    expand_reject_reason: Optional[str] = None
    original_expire_date: Optional[str] = None
