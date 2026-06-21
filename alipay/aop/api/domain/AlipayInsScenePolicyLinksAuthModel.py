#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsScenePolicyLinksAuthModel(AlipayModel):
    login_user_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_session_expiration: Optional[str] = None
    out_session_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    policy_nos: Optional[str] = None
    user_client: Optional[str] = None
