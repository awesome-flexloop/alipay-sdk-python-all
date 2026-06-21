#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContactUserInfo import ContactUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardPurchaseSignModel(AlipayModel):
    algorithm_name: Optional[str] = None
    alipay_identity_id: Optional[str] = None
    alipay_identity_type: Optional[str] = None
    cert_image: Optional[str] = None
    cert_image_back: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    cipher_type: Optional[str] = None
    contact_infos: Optional[List[ContactUserInfo]] = None
    legal_cert_back_image: Optional[str] = None
    legal_cert_front_image: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_name: Optional[str] = None
    legal_phone: Optional[str] = None
    open_id: Optional[str] = None
    out_request_no: Optional[str] = None
    public_rsa_key: Optional[str] = None
    user_name: Optional[str] = None
