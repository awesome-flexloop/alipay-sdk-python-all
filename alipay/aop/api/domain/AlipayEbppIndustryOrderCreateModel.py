#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryOrderCreateModel(AlipayModel):
    ability_code: Optional[str] = None
    bill_date: Optional[str] = None
    bill_key: Optional[str] = None
    biz_amount: Optional[str] = None
    biz_inst_short_name: Optional[str] = None
    biz_type: Optional[str] = None
    city_code: Optional[str] = None
    extend_field: Optional[str] = None
    fine_amount: Optional[str] = None
    identity_no: Optional[str] = None
    mobile: Optional[str] = None
    out_order_no: Optional[str] = None
    owner_name: Optional[str] = None
    province_code: Optional[str] = None
    sub_biz_type: Optional[str] = None
