#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GetAgentStatusVO(AlipayModel):
    ai_assistant_opened_status: Optional[str] = None
    avatar_id: Optional[str] = None
    legal_status: Optional[str] = None
    redirect_url: Optional[str] = None
