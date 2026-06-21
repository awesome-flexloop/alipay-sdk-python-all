#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentFile import RentFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentHeadLeaseExtInfo(AlipayModel):
    head_lease_after_coupon_price: Optional[str] = None
    head_lease_buyout_price: Optional[str] = None
    head_lease_max_overdue_count: Optional[str] = None
    head_lease_max_overdue_days: Optional[str] = None
    head_lease_order_id: Optional[str] = None
    head_lease_pre_coupon_price: Optional[str] = None
    head_lease_protocol: Optional[RentFile] = None
    platform_service_protocol: Optional[RentFile] = None
