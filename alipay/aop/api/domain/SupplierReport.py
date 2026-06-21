#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierReport(AlipayModel):
    channel: Optional[str] = None
    operator_id: Optional[str] = None
    operator_type: Optional[str] = None
    order_date: Optional[str] = None
    remark: Optional[str] = None
    state: Optional[str] = None
    supplier_id: Optional[str] = None
    supplier_report_id: Optional[str] = None
    unique_id: Optional[str] = None
    warehouse_code: Optional[str] = None
