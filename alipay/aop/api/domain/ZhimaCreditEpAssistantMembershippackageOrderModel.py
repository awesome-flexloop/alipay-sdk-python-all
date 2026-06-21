#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAssistantMembershippackageOrderModel(AlipayModel):
    duration_quantity: Optional[str] = None
    duration_unit: Optional[str] = None
    exclude_license_list: Optional[str] = None
    license_num: Optional[str] = None
    order_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    package_id: Optional[str] = None
