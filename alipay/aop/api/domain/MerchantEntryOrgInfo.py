#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantEntryOrgInfo(AlipayModel):
    expired_date_is_long_term: Optional[str] = None
    merchant_type: Optional[str] = None
    org_address: Optional[str] = None
    org_business_scope: Optional[str] = None
    org_cert_image: Optional[str] = None
    org_cert_no: Optional[str] = None
    org_cert_type: Optional[str] = None
    org_expired_date: Optional[str] = None
    org_name: Optional[str] = None
