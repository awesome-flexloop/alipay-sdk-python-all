#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SaleControlDetail import SaleControlDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleControl(AlipayModel):
    airline_no: Optional[str] = None
    desc: Optional[str] = None
    detail: Optional[SaleControlDetail] = None
    type: Optional[str] = None
