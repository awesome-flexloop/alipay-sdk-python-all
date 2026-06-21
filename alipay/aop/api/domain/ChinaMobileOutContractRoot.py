#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChinaMobileHead import ChinaMobileHead
from alipay.aop.api.domain.ChinaMobileOutBody import ChinaMobileOutBody
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChinaMobileOutContractRoot(AlipayModel):
    body: Optional[ChinaMobileOutBody] = None
    head: Optional[ChinaMobileHead] = None
