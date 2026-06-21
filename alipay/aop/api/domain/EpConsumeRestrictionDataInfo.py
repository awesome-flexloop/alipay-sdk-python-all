#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpConsumeRestrictionInfo import EpConsumeRestrictionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpConsumeRestrictionDataInfo(AlipayModel):
    hits: Optional[List[EpConsumeRestrictionInfo]] = None
    total: Optional[str] = None
