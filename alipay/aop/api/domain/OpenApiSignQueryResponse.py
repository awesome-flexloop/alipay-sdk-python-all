#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiSignQueryResponse(AlipayModel):
    agreement_no: Optional[str] = None
    invalid_time: Optional[str] = None
    personal_product_code: Optional[str] = None
    pricipal_type: Optional[str] = None
    principal_id: Optional[str] = None
    principal_open_id: Optional[str] = None
    sign_scene: Optional[str] = None
    sign_time: Optional[str] = None
    status: Optional[str] = None
    third_party_type: Optional[str] = None
    valid_time: Optional[str] = None
