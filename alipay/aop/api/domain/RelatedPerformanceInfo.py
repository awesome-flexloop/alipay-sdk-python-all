#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RelatedPerformanceInfo(AlipayModel):
    address: Optional[str] = None
    cancel_date: Optional[str] = None
    city: Optional[str] = None
    con_form: Optional[str] = None
    county: Optional[str] = None
    credit_code: Optional[str] = None
    currency: Optional[str] = None
    ent_id: Optional[str] = None
    ent_name: Optional[str] = None
    ent_status: Optional[str] = None
    ent_type: Optional[str] = None
    es_date: Optional[str] = None
    funde_ratio: Optional[str] = None
    funded_ratio: Optional[str] = None
    industry_code: Optional[str] = None
    industry_name: Optional[str] = None
    industry_phy_code: Optional[str] = None
    industry_phy_name: Optional[str] = None
    position: Optional[str] = None
    province: Optional[str] = None
    reg_cap: Optional[str] = None
    reg_cap_cur: Optional[str] = None
    reg_city: Optional[str] = None
    reg_no: Optional[str] = None
    revoke_date: Optional[str] = None
    ry_name: Optional[str] = None
    sub_conam: Optional[str] = None
