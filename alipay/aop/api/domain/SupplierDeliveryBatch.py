#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierDeliveryBatch(AlipayModel):
    actual_amount: Optional[str] = None
    batch_no: Optional[str] = None
    expire_date: Optional[str] = None
    produce_code: Optional[str] = None
    produce_date: Optional[str] = None
