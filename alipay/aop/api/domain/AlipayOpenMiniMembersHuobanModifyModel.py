#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMembersHuobanModifyModel(AlipayModel):
    domain_account: Optional[str] = None
    login_id: Optional[str] = None
    old_login_id: Optional[str] = None
    operate_app_id: Optional[str] = None
    type: Optional[str] = None
