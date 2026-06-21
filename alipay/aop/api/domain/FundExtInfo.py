#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundExtInfo(AlipayModel):
    fund_identity: Optional[str] = None
    fund_identity_type: Optional[str] = None
