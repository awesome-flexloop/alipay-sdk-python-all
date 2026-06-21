#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandTrademarkInfoOpenApi(AlipayModel):
    address: Optional[str] = None
    category_code: Optional[str] = None
    end_date: Optional[str] = None
    name: Optional[str] = None
    owner: Optional[str] = None
    reg_no: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
