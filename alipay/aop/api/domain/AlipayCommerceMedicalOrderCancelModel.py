#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOrderCancelModel(AlipayModel):
    order_no: Optional[str] = None
    reason: Optional[str] = None
    reason_code: Optional[str] = None
