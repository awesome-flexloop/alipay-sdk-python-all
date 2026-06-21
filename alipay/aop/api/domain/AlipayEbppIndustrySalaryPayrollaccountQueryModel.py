#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySalaryPayrollaccountQueryModel(AlipayModel):
    acct_type: Optional[str] = None
    biz_scene: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_id: Optional[str] = None
    product_code: Optional[str] = None
    sign_xml: Optional[str] = None
