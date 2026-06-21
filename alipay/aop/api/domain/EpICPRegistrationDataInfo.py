#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpICPRegistrationInfo import EpICPRegistrationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpICPRegistrationDataInfo(AlipayModel):
    hits: Optional[List[EpICPRegistrationInfo]] = None
    total: Optional[str] = None
