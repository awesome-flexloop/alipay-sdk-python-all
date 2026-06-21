#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantSiteInfo import MerchantSiteInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasSecondmerchantOnlineMaintainModel(AlipayModel):
    contact_email: Optional[str] = None
    contact_no: Optional[str] = None
    cs_email: Optional[str] = None
    cs_no: Optional[str] = None
    register_address: Optional[str] = None
    register_country: Optional[str] = None
    registration_no: Optional[str] = None
    representative_id: Optional[str] = None
    representative_name: Optional[str] = None
    representative_nationality: Optional[str] = None
    secondary_merchant_id: Optional[str] = None
    secondary_merchant_industry: Optional[str] = None
    secondary_merchant_name: Optional[str] = None
    secondary_merchant_type: Optional[str] = None
    settlement_no: Optional[str] = None
    shareholder_id: Optional[str] = None
    shareholder_name: Optional[str] = None
    shareholder_nationality: Optional[str] = None
    site_infos: Optional[List[MerchantSiteInfo]] = None
