#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TbapiQueryAmountBizContent(AlipayModel):
    amt_group: Optional[str] = None
    amt_prods: Optional[str] = None
    request_from: Optional[str] = None
    scene: Optional[str] = None
