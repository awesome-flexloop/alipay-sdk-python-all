#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpShareHolderInfo import EpShareHolderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpShareHolderDataInfo(AlipayModel):
    hits: Optional[List[EpShareHolderInfo]] = None
    total: Optional[str] = None
