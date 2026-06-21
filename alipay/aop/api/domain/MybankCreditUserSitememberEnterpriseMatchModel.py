#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditUserSitememberEnterpriseMatchModel(AlipayModel):
    business_reg_no: Optional[str] = None
    company_name: Optional[str] = None
    site: Optional[str] = None
    site_login_id: Optional[str] = None
    social_credit_code: Optional[str] = None
