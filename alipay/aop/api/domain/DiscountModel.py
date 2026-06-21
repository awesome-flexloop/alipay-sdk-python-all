#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountModel(AlipayModel):
    term_discount: Optional[str] = None
    term_no: Optional[str] = None
