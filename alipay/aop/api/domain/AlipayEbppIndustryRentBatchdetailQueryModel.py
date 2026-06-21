#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRentBatchdetailQueryModel(AlipayModel):
    accfund_center_no: Optional[str] = None
    account_no: Optional[str] = None
    batch_no: Optional[str] = None
    bill_date: Optional[str] = None
    city_code: Optional[str] = None
    org_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
