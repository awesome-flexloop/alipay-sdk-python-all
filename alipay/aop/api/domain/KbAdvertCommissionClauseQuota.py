#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertCommissionClauseQuota(AlipayModel):
    quota_amount_end: Optional[str] = None
    quota_amount_start: Optional[str] = None
