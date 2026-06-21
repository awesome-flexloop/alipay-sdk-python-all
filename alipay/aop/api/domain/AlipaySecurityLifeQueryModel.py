#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApeRecContext import ApeRecContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityLifeQueryModel(AlipayModel):
    dsfg: Optional[List[ApeRecContext]] = None
    grt: Optional[str] = None
    hh: Optional[str] = None
    sdgd: Optional[str] = None
    xcvb: Optional[str] = None
