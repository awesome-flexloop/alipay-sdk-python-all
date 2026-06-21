#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReliableEnterpriseProfilesDTO(AlipayModel):
    access_channel: Optional[str] = None
    activity_level: Optional[str] = None
    auth_type: Optional[str] = None
    biz_license_no: Optional[str] = None
    biz_license_url: Optional[str] = None
    count_employee: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    platform_gmt_create: Optional[str] = None
    sign_fund_inst_id: Optional[str] = None
    tax_no: Optional[str] = None
    utm_chain: Optional[str] = None
    utm_content: Optional[str] = None
    utm_source: Optional[str] = None
