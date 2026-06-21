#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantChargeInfo(AlipayModel):
    certify_id: Optional[str] = None
    charge_type: Optional[str] = None
    error_code: Optional[str] = None
