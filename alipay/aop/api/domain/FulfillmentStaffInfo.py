#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FulfillmentStaffInfo(AlipayModel):
    department: Optional[str] = None
    organization: Optional[str] = None
    phone: Optional[str] = None
    service_count: Optional[str] = None
    staff_name: Optional[str] = None
    title: Optional[str] = None
    work_years: Optional[str] = None
