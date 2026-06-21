#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerMembersDeleteModel(AlipayModel):
    app_origin: Optional[str] = None
    domain_account: Optional[str] = None
    login_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    type: Optional[str] = None
