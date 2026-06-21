#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduPayItems(AlipayModel):
    item_mandatory: Optional[str] = None
    item_maximum: Optional[str] = None
    item_name: Optional[str] = None
    item_price: Optional[str] = None
    item_serial_number: Optional[str] = None
