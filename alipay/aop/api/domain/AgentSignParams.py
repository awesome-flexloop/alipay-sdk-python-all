#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccessParams import AccessParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentSignParams(AlipayModel):
    access_params: Optional[AccessParams] = None
    external_agreement_no: Optional[str] = None
    external_logon_id: Optional[str] = None
    external_user_id: Optional[str] = None
    personal_product_code: Optional[str] = None
