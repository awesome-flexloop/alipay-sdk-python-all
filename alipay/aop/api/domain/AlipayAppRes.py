#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAppRes(AlipayModel):
    action_type: Optional[str] = None
    app_principal_risk_memo: Optional[str] = None
    app_risk_memo: Optional[str] = None
    app_status: Optional[str] = None
    desc: Optional[str] = None
    icon: Optional[str] = None
    limitation_tag: Optional[str] = None
    mini_app_id: Optional[str] = None
    name: Optional[str] = None
    risk_type: Optional[str] = None
    url: Optional[str] = None
