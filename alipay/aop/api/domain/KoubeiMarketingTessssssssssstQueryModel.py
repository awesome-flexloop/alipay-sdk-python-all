#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.domain.SpiInputObject import SpiInputObject
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingTessssssssssstQueryModel(AlipayModel):
    age: Optional[str] = None
    height: Optional[str] = None
    object: Optional[SpiInputObject] = None
    params: Optional[AccessParams] = None
    x_name: Optional[str] = None
