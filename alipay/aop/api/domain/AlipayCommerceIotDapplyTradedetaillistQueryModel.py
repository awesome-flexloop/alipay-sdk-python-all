#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDapplyTradedetaillistQueryModel(AlipayModel):
    offset: Optional[str] = None
    page_size: Optional[str] = None
    stat_end: Optional[str] = None
    stat_start: Optional[str] = None
