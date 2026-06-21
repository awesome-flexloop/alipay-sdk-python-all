#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductProvider(AlipayModel):
    agency: Optional[str] = None
    agency_name: Optional[str] = None
    biz_type: Optional[str] = None
    id: Optional[str] = None
    sub_biz_type: Optional[str] = None
    sub_operator: Optional[str] = None
    sub_operator_name: Optional[str] = None
