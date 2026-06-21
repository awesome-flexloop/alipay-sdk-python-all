#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantWeikeBilltaxModifyModel(AlipayModel):
    actual_tax: Optional[str] = None
    alipay_trans_serial_no: Optional[str] = None
    bill_month: Optional[str] = None
    bill_no: Optional[str] = None
    bill_version: Optional[str] = None
    expect_tax: Optional[str] = None
    gmt_modified: Optional[str] = None
    out_biz_no: Optional[str] = None
    tax_rebate: Optional[str] = None
    tax_rebate_gmt_pay: Optional[str] = None
    tax_rebate_serial_no: Optional[str] = None
    weike_user_id: Optional[str] = None
