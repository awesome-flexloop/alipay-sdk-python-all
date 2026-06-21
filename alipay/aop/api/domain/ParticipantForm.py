#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParticipantForm(AlipayModel):
    ext_info: Optional[str] = None
    identity_id: Optional[str] = None
    identity_type: Optional[str] = None
    principal_open_id: Optional[str] = None
    real_name: Optional[str] = None
