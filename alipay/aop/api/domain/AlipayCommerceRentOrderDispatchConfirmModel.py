#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderDispatchConfirmModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    operation_type: Optional[str] = None
    reason_desc: Optional[str] = None
    rent_dispatch_id: Optional[str] = None
