#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateCustomerRequest(AlipayModel):
    bd: Optional[str] = None
    charge_person_name: Optional[str] = None
    cid: Optional[str] = None
    cloud_tag: Optional[str] = None
    country: Optional[str] = None
    customer_industry: Optional[str] = None
    customer_short_name: Optional[str] = None
    customer_source: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    ep_reg_no: Optional[str] = None
    ep_status: Optional[str] = None
    ep_type: Optional[str] = None
    established_date: Optional[str] = None
    industry: Optional[str] = None
    industry_category: Optional[str] = None
    key_customer: Optional[str] = None
    leads_cloud_tag: Optional[str] = None
    location: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    platform_cloud_tag: Optional[str] = None
    pub_cloud_first_level_industry: Optional[str] = None
    pub_cloud_second_level_industry: Optional[str] = None
    region: Optional[str] = None
    registered_address: Optional[str] = None
    registered_capital: Optional[str] = None
    social_security_account: Optional[str] = None
