#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceRiskWarningAddModel(AlipayModel):
    out_risk_id: Optional[str] = None
    risk_info: Optional[str] = None
