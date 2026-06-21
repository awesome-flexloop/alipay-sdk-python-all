#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpShareholderTotal(AlipayModel):
    funding_method: Optional[str] = None
    paid_currency: Optional[str] = None
    shareholding_percent: Optional[str] = None
    shareholding_type: Optional[str] = None
    shares_num: Optional[str] = None
