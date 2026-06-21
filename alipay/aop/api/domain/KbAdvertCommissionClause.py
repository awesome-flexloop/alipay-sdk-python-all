#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbAdvertPercentageCommissionClause import KbAdvertPercentageCommissionClause
from alipay.aop.api.domain.KbAdvertPreserveCommissionClause import KbAdvertPreserveCommissionClause
from alipay.aop.api.domain.KbAdvertQuotaCommissionClause import KbAdvertQuotaCommissionClause
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertCommissionClause(AlipayModel):
    clause_type: Optional[str] = None
    percentage_clause: Optional[KbAdvertPercentageCommissionClause] = None
    preserve_clause: Optional[KbAdvertPreserveCommissionClause] = None
    quota_clause: Optional[KbAdvertQuotaCommissionClause] = None
