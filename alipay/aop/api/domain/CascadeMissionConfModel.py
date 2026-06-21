#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbAdvertCommissionClause import KbAdvertCommissionClause
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CascadeMissionConfModel(AlipayModel):
    commission_clause: Optional[List[KbAdvertCommissionClause]] = None
    commission_user_type: Optional[str] = None
