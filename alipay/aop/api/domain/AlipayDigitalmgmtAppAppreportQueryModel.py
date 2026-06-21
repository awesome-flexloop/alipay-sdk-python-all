#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtAppAppreportQueryModel(AlipayModel):
    client_id: Optional[str] = None
    product_code: Optional[str] = None
    trace_id: Optional[str] = None
