#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpMemberInfo import EpMemberInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpMemberDataInfo(AlipayModel):
    hits: Optional[List[EpMemberInfo]] = None
    total: Optional[str] = None
