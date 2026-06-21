#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundConfirmActivityInfo(AlipayModel):
    activity_id: Optional[str] = None
    quantity: Optional[str] = None
    voucher_code_list: Optional[str] = None
