#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VerifyOrderInfo import VerifyOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateVerifyConsultModel(AlipayModel):
    verify_info: Optional[VerifyOrderInfo] = None
    verify_request_id: Optional[str] = None
