#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantBaseInfoResponse(AlipayModel):
    city: Optional[str] = None
    corp_address: Optional[str] = None
    corp_name: Optional[str] = None
    corp_nature_code: Optional[str] = None
    corp_type: Optional[str] = None
    currency_name: Optional[str] = None
    district: Optional[str] = None
    district_encode: Optional[str] = None
    established_date: Optional[str] = None
    industry_code: Optional[str] = None
    is_latest: Optional[str] = None
    issue_date: Optional[str] = None
    legal_representative: Optional[str] = None
    legal_representative_id: Optional[str] = None
    operating_dur: Optional[str] = None
    operating_scope: Optional[str] = None
    operating_status: Optional[str] = None
    org_code: Optional[str] = None
    province: Optional[str] = None
    record_authority: Optional[str] = None
    reg_capital_pub: Optional[str] = None
    reg_num: Optional[str] = None
    telephone: Optional[str] = None
    third_level_industry: Optional[str] = None
    unified_social_credit_code: Optional[str] = None
    used_name: Optional[str] = None
    website: Optional[str] = None
