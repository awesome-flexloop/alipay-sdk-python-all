#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobPayslipInitializeModel(AlipayModel):
    alipay_login_id: Optional[str] = None
    back_url: Optional[str] = None
    company_name: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
