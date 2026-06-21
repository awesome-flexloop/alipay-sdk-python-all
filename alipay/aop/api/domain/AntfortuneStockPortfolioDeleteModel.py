#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockPortfolioDeleteModel(AlipayModel):
    open_id: Optional[str] = None
    symbol_list: Optional[str] = None
    user_id: Optional[str] = None
