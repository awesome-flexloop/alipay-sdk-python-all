#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierItemAttrField(AlipayModel):
    field_code: Optional[str] = None
    field_name: Optional[str] = None
    field_val: Optional[str] = None
