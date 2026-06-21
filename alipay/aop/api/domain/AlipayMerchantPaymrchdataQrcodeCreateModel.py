#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContactPerson import ContactPerson
from alipay.aop.api.domain.MccInfo import MccInfo
from alipay.aop.api.domain.MdAddressInfo import MdAddressInfo
from alipay.aop.api.domain.MdCertificateInfo import MdCertificateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantPaymrchdataQrcodeCreateModel(AlipayModel):
    business_address_info: Optional[MdAddressInfo] = None
    certificate_infos: Optional[List[MdCertificateInfo]] = None
    contact_persons: Optional[List[ContactPerson]] = None
    external_id: Optional[str] = None
    mcc_info: Optional[MccInfo] = None
    merchant_name: Optional[str] = None
    shop_door_pic: Optional[str] = None
    source: Optional[str] = None
