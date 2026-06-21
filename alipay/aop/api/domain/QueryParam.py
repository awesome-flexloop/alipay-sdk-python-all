#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ShowText import ShowText
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryParam(AlipayModel):
    ftoken: Optional[str] = None
    show_text: Optional[ShowText] = None
    trade_no: Optional[str] = None
