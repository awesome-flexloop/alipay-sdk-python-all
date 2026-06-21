#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnrolledMerchantResult(AlipayModel):
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    merchant_id: Optional[str] = None
    result: Optional[str] = None
