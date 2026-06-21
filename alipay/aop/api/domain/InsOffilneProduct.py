#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOffilneProduct(AlipayModel):
    biz_data: Optional[str] = None
    prod_code: Optional[str] = None
    prod_name: Optional[str] = None
