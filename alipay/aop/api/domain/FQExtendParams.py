#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FQExtendParams(AlipayModel):
    fq_number: Optional[str] = None
    fq_seller_percent: Optional[str] = None
