#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceRiskApplyModel(AlipayModel):
    asset_type: Optional[str] = None
    request_id: Optional[str] = None
    risk_object: Optional[str] = None
    risk_type: Optional[str] = None
