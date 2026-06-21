#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbAdvertCommissionClause import KbAdvertCommissionClause
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertMissionSubject(AlipayModel):
    commission_clause_list: Optional[List[KbAdvertCommissionClause]] = None
    subject_biz_id: Optional[str] = None
    subject_type: Optional[str] = None
