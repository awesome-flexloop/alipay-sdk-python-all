#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleDeductSignVO(AlipayModel):
    deduct_sign_pid: Optional[str] = None
    deduct_sign_status: Optional[str] = None
    deduct_sign_type: Optional[str] = None
