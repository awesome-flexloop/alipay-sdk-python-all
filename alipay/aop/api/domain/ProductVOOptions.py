#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductVOOptions(AlipayModel):
    include_condition_group: Optional[str] = None
    include_prod_base: Optional[str] = None
    include_prod_ip: Optional[str] = None
    include_prod_lo: Optional[str] = None
    include_prod_mark: Optional[str] = None
    include_prod_rel: Optional[str] = None
    include_prod_ri: Optional[str] = None
