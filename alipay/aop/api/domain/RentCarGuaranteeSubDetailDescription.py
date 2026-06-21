#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentCarTableInfo import RentCarTableInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarGuaranteeSubDetailDescription(AlipayModel):
    desc: Optional[str] = None
    table: Optional[List[RentCarTableInfo]] = None
    title: Optional[str] = None
