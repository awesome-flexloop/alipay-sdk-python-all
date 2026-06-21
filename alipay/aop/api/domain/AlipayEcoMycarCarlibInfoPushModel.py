#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCarlibInfoPushModel(AlipayModel):
    brand: Optional[str] = None
    cc: Optional[str] = None
    company: Optional[str] = None
    engine: Optional[str] = None
    marker: Optional[str] = None
    prod_year: Optional[str] = None
    serie: Optional[str] = None
    style: Optional[str] = None
