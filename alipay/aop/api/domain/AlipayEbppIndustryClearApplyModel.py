#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryClearApplyModel(AlipayModel):
    biz_type: Optional[str] = None
    business_date: Optional[str] = None
    memo: Optional[str] = None
    org_code: Optional[str] = None
    passive_no: Optional[str] = None
    sub_org_code: Optional[str] = None
