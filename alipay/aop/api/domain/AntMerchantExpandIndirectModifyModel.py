#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.BankCardInfo import BankCardInfo
from alipay.aop.api.domain.ContactInfo import ContactInfo
from alipay.aop.api.domain.SiteInfo import SiteInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectModifyModel(AlipayModel):
    address_info: Optional[List[AddressInfo]] = None
    alias_name: Optional[str] = None
    bankcard_info: Optional[List[BankCardInfo]] = None
    business_license: Optional[str] = None
    business_license_type: Optional[str] = None
    category_id: Optional[str] = None
    contact_info: Optional[List[ContactInfo]] = None
    external_id: Optional[str] = None
    logon_id: Optional[str] = None
    mcc: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    org_pid: Optional[str] = None
    pay_code_info: Optional[str] = None
    service_codes: Optional[str] = None
    service_phone: Optional[str] = None
    site_info: Optional[List[SiteInfo]] = None
    source: Optional[str] = None
    sub_merchant_id: Optional[str] = None
