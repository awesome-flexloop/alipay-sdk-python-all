#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContactInfo import ContactInfo
from alipay.aop.api.domain.SiteInfo import SiteInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectZftforcCreateModel(AlipayModel):
    alias_name: Optional[str] = None
    alipay_logon_id: Optional[str] = None
    binding_alipay_logon_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    city_name: Optional[str] = None
    contact_infos: Optional[List[ContactInfo]] = None
    external_id: Optional[str] = None
    jump_back_url: Optional[str] = None
    mcc: Optional[str] = None
    merchant_type_forc: Optional[str] = None
    name: Optional[str] = None
    province_name: Optional[str] = None
    service: Optional[str] = None
    sign_time_with_isv: Optional[str] = None
    sites: Optional[List[SiteInfo]] = None
    sub_scene: Optional[str] = None
