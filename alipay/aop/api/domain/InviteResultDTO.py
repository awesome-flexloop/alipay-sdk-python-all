#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InviteResultDTO(AlipayModel):
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    process_id: Optional[str] = None
