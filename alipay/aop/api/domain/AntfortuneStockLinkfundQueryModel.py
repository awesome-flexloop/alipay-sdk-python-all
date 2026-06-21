#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockLinkfundQueryModel(AlipayModel):
    ret_limit: Optional[str] = None
    symbol: Optional[str] = None
