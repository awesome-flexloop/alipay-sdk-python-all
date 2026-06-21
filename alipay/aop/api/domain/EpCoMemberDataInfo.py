#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpCoMemberInfo import EpCoMemberInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCoMemberDataInfo(AlipayModel):
    hits: Optional[List[EpCoMemberInfo]] = None
    total: Optional[str] = None
