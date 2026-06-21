#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVReceiptApplyResultDTO(AlipayModel):
    apply_result_code: Optional[str] = None
    apply_result_message: Optional[str] = None
    email: Optional[str] = None
    pre_order_id: Optional[str] = None
    receipt_type: Optional[str] = None
