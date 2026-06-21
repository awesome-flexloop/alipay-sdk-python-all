#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementUnsignModel(AlipayModel):
    agreement_no: Optional[str] = None
    alipay_logon_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    extend_params: Optional[str] = None
    external_agreement_no: Optional[str] = None
    operate_type: Optional[str] = None
    personal_product_code: Optional[str] = None
    sign_scene: Optional[str] = None
    third_party_type: Optional[str] = None
