#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpAdminPenaltyInfo import EpAdminPenaltyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAdminPenaltyDataInfo(AlipayModel):
    hits: Optional[List[EpAdminPenaltyInfo]] = None
    total: Optional[str] = None
