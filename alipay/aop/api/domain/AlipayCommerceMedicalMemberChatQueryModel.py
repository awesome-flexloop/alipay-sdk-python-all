#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMemberChatQueryModel(AlipayModel):
    open_id: Optional[str] = None
    query_type: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
