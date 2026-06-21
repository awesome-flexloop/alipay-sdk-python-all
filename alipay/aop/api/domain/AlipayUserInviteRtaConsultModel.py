#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserInviteRtaConsultModel(AlipayModel):
    encrypt_type: Optional[str] = None
    open_id: Optional[str] = None
    principal: Optional[str] = None
    principal_type: Optional[str] = None
    target_crowd_package_key: Optional[str] = None
