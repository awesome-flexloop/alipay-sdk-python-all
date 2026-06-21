#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceJunengLoanQueryModel(AlipayModel):
    extension_info: Optional[str] = None
    hashed_cert_no: Optional[str] = None
    institution_uuid: Optional[str] = None
    request_uuid: Optional[str] = None
    user_feature: Optional[str] = None
