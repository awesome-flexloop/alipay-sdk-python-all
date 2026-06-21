#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantWeikeBillModifyModel(AlipayModel):
    actual_service_charge: Optional[str] = None
    alipay_trans_serial_no: Optional[str] = None
    bill_month: Optional[str] = None
    bill_no: Optional[str] = None
    bill_version: Optional[str] = None
    current_actual_service_charge: Optional[str] = None
    current_expect_service_charge: Optional[str] = None
    current_user_task_count: Optional[str] = None
    expect_service_charge: Optional[str] = None
    expect_tax: Optional[str] = None
    gmt_modified: Optional[str] = None
    gmt_pay: Optional[str] = None
    out_biz_no: Optional[str] = None
    paid_charge_tax_include: Optional[str] = None
    paid_service_charge: Optional[str] = None
    service_charge_serial_no: Optional[str] = None
    to_pay_service_charge: Optional[str] = None
    weike_user_id: Optional[str] = None
