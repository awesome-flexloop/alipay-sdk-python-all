#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HelloHq import HelloHq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDataQueryModel(AlipayModel):
    hello_hq: Optional[HelloHq] = None
    order_no: Optional[str] = None
