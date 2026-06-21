#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRentBillQueryModel(AlipayModel):
    cert_num: Optional[str] = None
    cert_type: Optional[str] = None
    end_time: Optional[str] = None
    enterprise_credit_no: Optional[str] = None
    enterprise_name: Optional[str] = None
    enterprise_proof: Optional[str] = None
    org_code: Optional[str] = None
    start_date: Optional[str] = None
    user_name: Optional[str] = None
