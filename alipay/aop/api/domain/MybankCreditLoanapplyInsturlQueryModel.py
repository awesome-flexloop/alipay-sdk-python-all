#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyInsturlQueryModel(AlipayModel):
    arrangement_no: Optional[str] = None
    biz_type: Optional[str] = None
    cert_no: Optional[str] = None
    cust_group_code: Optional[str] = None
    ext_business_license_no: Optional[str] = None
    ext_user_id: Optional[str] = None
    mobile: Optional[str] = None
    op_pd_code: Optional[str] = None
    open_id: Optional[str] = None
    org_channel_code: Optional[str] = None
    url_type: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
