#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.MerchantCertificateInfo import MerchantCertificateInfo
from alipay.aop.api.domain.MerchantContactPerson import MerchantContactPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandSceneRoleModifyModel(AlipayModel):
    alias_name: Optional[str] = None
    business_address: Optional[AddressInfo] = None
    category_code: Optional[str] = None
    contact_persons: Optional[MerchantContactPerson] = None
    contact_phones: Optional[str] = None
    external_id: Optional[str] = None
    legal_info: Optional[MerchantCertificateInfo] = None
    license_info: Optional[MerchantCertificateInfo] = None
    master_partner_id: Optional[str] = None
    name: Optional[str] = None
    out_door_pic: Optional[str] = None
    partner_id: Optional[str] = None
    scene: Optional[str] = None
    service_phones: Optional[str] = None
    settle_alipay_logon_id: Optional[str] = None
