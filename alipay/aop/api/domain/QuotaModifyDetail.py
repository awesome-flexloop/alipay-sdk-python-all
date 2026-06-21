#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaModifyDetail(AlipayModel):
    agreement_no: Optional[str] = None
    error_code: Optional[str] = None
    fail_reason: Optional[str] = None
    success: Optional[str] = None
