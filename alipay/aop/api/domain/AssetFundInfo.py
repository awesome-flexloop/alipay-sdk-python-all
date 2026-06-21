#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetFundInfo(AlipayModel):
    amount: Optional[str] = None
    fund_account: Optional[str] = None
    fund_type: Optional[str] = None
    settle_dead_line: Optional[str] = None
    settle_mode: Optional[str] = None
