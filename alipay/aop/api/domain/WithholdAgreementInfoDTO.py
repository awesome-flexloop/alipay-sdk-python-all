#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WithholdAgreementInfoDTO(AlipayModel):
    agreement_no: Optional[str] = None
    alipay_logon_id: Optional[str] = None
    external_agreement_no: Optional[str] = None
    invalid_time: Optional[str] = None
    personal_product_code: Optional[str] = None
    sign_scene: Optional[str] = None
    sign_time: Optional[str] = None
    unsign_time: Optional[str] = None
    valid_time: Optional[str] = None
