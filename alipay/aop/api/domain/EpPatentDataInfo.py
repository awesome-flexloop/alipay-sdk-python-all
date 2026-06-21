#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpPatentInfo import EpPatentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpPatentDataInfo(AlipayModel):
    hits: Optional[List[EpPatentInfo]] = None
    total: Optional[str] = None
