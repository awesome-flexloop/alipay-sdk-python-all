#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVReceiptApplyDTO(AlipayModel):
    email: Optional[str] = None
    pre_order_id: Optional[str] = None
    receipt_type: Optional[str] = None
