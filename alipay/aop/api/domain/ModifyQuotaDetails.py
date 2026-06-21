#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModifyQuotaDetails(AlipayModel):
    quota_amount: Optional[str] = None
    quota_dimension: Optional[str] = None
    role: Optional[str] = None
