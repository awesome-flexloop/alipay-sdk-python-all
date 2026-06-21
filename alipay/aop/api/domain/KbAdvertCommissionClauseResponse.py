#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbAdvertCommissionClausePercentageResponse import KbAdvertCommissionClausePercentageResponse
from alipay.aop.api.domain.KbAdvertCommissionClauseQuotaResponse import KbAdvertCommissionClauseQuotaResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertCommissionClauseResponse(AlipayModel):
    percentage_clause: Optional[KbAdvertCommissionClausePercentageResponse] = None
    quota_clause: Optional[KbAdvertCommissionClauseQuotaResponse] = None
    type: Optional[str] = None
