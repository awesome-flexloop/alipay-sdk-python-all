#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRentBillbatchQueryModel(AlipayModel):
    account_no: Optional[str] = None
    bill_date: Optional[str] = None
    city_code: Optional[str] = None
    org_code: Optional[str] = None
