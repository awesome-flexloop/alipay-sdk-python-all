#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryPackageDetail import DeliveryPackageDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryPackageVO(AlipayModel):
    delivery_order_code: Optional[str] = None
    delivery_order_id: Optional[str] = None
    delivery_package_detail_list: Optional[List[DeliveryPackageDetail]] = None
    express_code: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    logistics_code: Optional[str] = None
    package_code: Optional[str] = None
    warehouse_code: Optional[str] = None
    work_order_id: Optional[str] = None
