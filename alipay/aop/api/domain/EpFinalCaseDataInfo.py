#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpFinalCaseInfo import EpFinalCaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpFinalCaseDataInfo(AlipayModel):
    hits: Optional[List[EpFinalCaseInfo]] = None
    total: Optional[str] = None
