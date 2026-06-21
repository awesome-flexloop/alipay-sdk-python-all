#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierReportDetail(AlipayModel):
    batch_code: Optional[str] = None
    expire_date: Optional[str] = None
    goods_code: Optional[str] = None
    inventory_type: Optional[str] = None
    price: Optional[str] = None
    production_date: Optional[str] = None
    quantity_diff: Optional[str] = None
    report_type: Optional[str] = None
    supplier_report_detail_id: Optional[str] = None
    supplier_report_id: Optional[str] = None
