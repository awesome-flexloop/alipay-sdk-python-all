#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommercePropertyStaffQueryModel(AlipayModel):
    name: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    phone: Optional[str] = None
    staff_id: Optional[str] = None
    staff_no: Optional[str] = None
