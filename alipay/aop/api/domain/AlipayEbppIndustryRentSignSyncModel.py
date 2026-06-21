#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRentSignSyncModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    enterprise_credit_no: Optional[str] = None
    enterprise_name: Optional[str] = None
    enterprise_no: Optional[str] = None
    enterprise_proof: Optional[str] = None
    org_code: Optional[str] = None
    rent_sign_status: Optional[str] = None
    rent_sign_type: Optional[str] = None
    request_party: Optional[str] = None
    user_name: Optional[str] = None
    user_record_no: Optional[str] = None
