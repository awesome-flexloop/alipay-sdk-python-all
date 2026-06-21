#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.ContactInfo import ContactInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectIsvModifyModel(AlipayModel):
    address_info: Optional[AddressInfo] = None
    alias_name: Optional[str] = None
    business_license: Optional[str] = None
    business_license_photo: Optional[str] = None
    business_license_type: Optional[str] = None
    contact_info: Optional[ContactInfo] = None
    mcc: Optional[str] = None
    name: Optional[str] = None
    service_phone: Optional[str] = None
    sub_merchant_id: Optional[str] = None
