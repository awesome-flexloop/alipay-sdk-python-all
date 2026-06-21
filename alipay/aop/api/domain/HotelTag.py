#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HotelTag(AlipayModel):
    support_breakfast: Optional[str] = None
    support_free_cancel: Optional[str] = None
    support_prepay: Optional[str] = None
    support_prepay_invoice: Optional[str] = None
    support_self_pay: Optional[str] = None
    support_special_invoice: Optional[str] = None
