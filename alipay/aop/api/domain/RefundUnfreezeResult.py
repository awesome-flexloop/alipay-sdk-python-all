#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundUnfreezeResult(AlipayModel):
    freeze_no: Optional[str] = None
    result_code: Optional[str] = None
    status: Optional[str] = None
    unfreeze_amount: Optional[str] = None
    unfreeze_no: Optional[str] = None
    unfreeze_time: Optional[str] = None
