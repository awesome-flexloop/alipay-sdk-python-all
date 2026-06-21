#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdatePartnerRequest(AlipayModel):
    bd: Optional[str] = None
    certificate_number: Optional[str] = None
    certificate_valid_date: Optional[str] = None
    charge_person_name: Optional[str] = None
    country: Optional[str] = None
    creator: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    ep_reg_no: Optional[str] = None
    ep_status: Optional[str] = None
    ep_type: Optional[str] = None
    established_date: Optional[str] = None
    industry: Optional[str] = None
    industry_category: Optional[str] = None
    is_effective: Optional[str] = None
    location: Optional[str] = None
    memo: Optional[str] = None
    partner_channel_type: Optional[str] = None
    partner_policy: Optional[str] = None
    partner_type_list: Optional[str] = None
    pid: Optional[str] = None
    policy_end_time: Optional[str] = None
    policy_no: Optional[str] = None
    policy_start_time: Optional[str] = None
    region: Optional[str] = None
    registered_address: Optional[str] = None
    registered_capital: Optional[str] = None
    risk_warning: Optional[str] = None
    social_security_account: Optional[str] = None
