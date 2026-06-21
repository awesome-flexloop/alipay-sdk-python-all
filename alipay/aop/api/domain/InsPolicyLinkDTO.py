#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPolicyLinkDTO(AlipayModel):
    authed_token: Optional[str] = None
    authed_url: Optional[str] = None
    expiration: Optional[str] = None
    policy_status: Optional[str] = None
    product_code: Optional[str] = None
    product_icon: Optional[str] = None
    product_name: Optional[str] = None
    product_plan_id: Optional[str] = None
