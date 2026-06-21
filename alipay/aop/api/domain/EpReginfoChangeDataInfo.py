#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpReginfoChangeInfo import EpReginfoChangeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpReginfoChangeDataInfo(AlipayModel):
    hits: Optional[List[EpReginfoChangeInfo]] = None
    total: Optional[str] = None
