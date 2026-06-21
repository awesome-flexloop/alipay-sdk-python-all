#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtendMedicalCard(AlipayModel):
    card_org_name: Optional[str] = None
    card_org_no: Optional[str] = None
    city: Optional[str] = None
    extend_params: Optional[str] = None
    gmt_sign: Optional[str] = None
    medical_card_id: Optional[str] = None
    medical_card_no: Optional[str] = None
    medical_card_type: Optional[str] = None
    out_user_card_no: Optional[str] = None
    out_user_name: Optional[str] = None
    sign_status: Optional[str] = None
