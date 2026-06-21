#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdXwbtestprodQueryModel(AlipayModel):
    in_a: Optional[str] = None
    province_code: Optional[str] = None
    qwe_dfgfd: Optional[str] = None
