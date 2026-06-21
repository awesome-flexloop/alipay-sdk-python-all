#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpVerdictPartiesInfo import EpVerdictPartiesInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpVerdictInfo(AlipayModel):
    case_cause: Optional[str] = None
    case_no: Optional[str] = None
    court: Optional[str] = None
    issue_date: Optional[str] = None
    judgment_date: Optional[str] = None
    parties: Optional[List[EpVerdictPartiesInfo]] = None
    payment_sum: Optional[str] = None
    title: Optional[str] = None
