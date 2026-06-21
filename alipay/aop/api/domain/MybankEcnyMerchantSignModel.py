#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcnyAddressInfo import EcnyAddressInfo
from alipay.aop.api.domain.UserBaseInfo import UserBaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyMerchantSignModel(AlipayModel):
    agreement_type: Optional[str] = None
    alipay_logon_id: Optional[str] = None
    business_address: Optional[EcnyAddressInfo] = None
    cert_file: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    concat_info: Optional[UserBaseInfo] = None
    ext_merchant_id: Optional[str] = None
    in_door_images: Optional[str] = None
    legal_rep_info: Optional[UserBaseInfo] = None
    mcc: Optional[str] = None
    merchant_alias_name: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_type: Optional[str] = None
    other_cert_files: Optional[str] = None
    other_cert_type: Optional[str] = None
    out_door_images: Optional[str] = None
    out_request_no: Optional[str] = None
    qualification_file: Optional[str] = None
    qualification_type: Optional[str] = None
    rate: Optional[str] = None
    wallet_id: Optional[str] = None
