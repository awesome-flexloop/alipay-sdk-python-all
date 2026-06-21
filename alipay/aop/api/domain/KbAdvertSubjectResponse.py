#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbAdvertCommissionClauseResponse import KbAdvertCommissionClauseResponse
from alipay.aop.api.domain.KbAdvertSubjectVoucherResponse import KbAdvertSubjectVoucherResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertSubjectResponse(AlipayModel):
    commission_clause: Optional[KbAdvertCommissionClauseResponse] = None
    type: Optional[str] = None
    voucher: Optional[KbAdvertSubjectVoucherResponse] = None
