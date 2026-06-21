#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VcpFundInfo(AlipayModel):
    display_account: Optional[str] = None
    fund_account: Optional[str] = None
    fund_type: Optional[str] = None
