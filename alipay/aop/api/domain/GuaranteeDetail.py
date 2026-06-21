#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GuaranteeDetail(AlipayModel):
    all_free: Optional[str] = None
    limit_amount: Optional[str] = None
