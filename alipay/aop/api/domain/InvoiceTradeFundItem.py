#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTradeFundItem(AlipayModel):
    amount: Optional[str] = None
    payment_tool_name: Optional[str] = None
    payment_tool_type: Optional[str] = None
