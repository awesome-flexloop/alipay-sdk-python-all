#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpBranchDetailInfo import EpBranchDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBranchDataInfo(AlipayModel):
    hits: Optional[List[EpBranchDetailInfo]] = None
    total: Optional[str] = None
