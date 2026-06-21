#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthmanagemDoctorSettleModel(AlipayModel):
    bill_amount: Optional[str] = None
    finance_detail_no: Optional[str] = None
    gmt_service: Optional[str] = None
    item_id: Optional[str] = None
    item_order_no: Optional[str] = None
    package_order_no: Optional[str] = None
