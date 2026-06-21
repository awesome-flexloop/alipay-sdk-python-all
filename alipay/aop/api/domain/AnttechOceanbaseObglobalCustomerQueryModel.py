#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCustomerQueryModel(AlipayModel):
    customer_name: Optional[str] = None
    customer_short_name: Optional[str] = None
