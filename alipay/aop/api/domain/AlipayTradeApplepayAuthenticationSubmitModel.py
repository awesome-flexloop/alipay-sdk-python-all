#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthenticationResult import AuthenticationResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeApplepayAuthenticationSubmitModel(AlipayModel):
    authentication_results: Optional[List[AuthenticationResult]] = None
    device_identifier: Optional[str] = None
    dpan_identifier: Optional[str] = None
    transaction_identifier: Optional[str] = None
