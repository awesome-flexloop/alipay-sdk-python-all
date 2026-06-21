#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.XwbTestData import XwbTestData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenServicemarketYcstestQueryModel(AlipayModel):
    in_1: Optional[str] = None
    in_2: Optional[str] = None
    in_3: Optional[str] = None
    in_4: Optional[str] = None
    in_5: Optional[str] = None
    in_6: Optional[XwbTestData] = None
