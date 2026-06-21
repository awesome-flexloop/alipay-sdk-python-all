#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthAuthenticationPreconsultModel(AlipayModel):
    identity_type: Optional[str] = None
    once_token: Optional[str] = None
    out_agreement_no: Optional[str] = None
    query_type: Optional[str] = None
    zm_service_id: Optional[str] = None
