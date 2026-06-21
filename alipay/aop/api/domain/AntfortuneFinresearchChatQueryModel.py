#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchChatQueryModel(AlipayModel):
    bu_unique_id: Optional[str] = None
    message_id: Optional[str] = None
    session_id: Optional[str] = None
    tenant_id: Optional[str] = None
