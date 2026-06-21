#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeAssetRequest(AlipayModel):
    agreement_no: Optional[str] = None
    asset_amount: Optional[str] = None
    asset_code: Optional[str] = None
    portable: Optional[str] = None
    subject: Optional[str] = None
