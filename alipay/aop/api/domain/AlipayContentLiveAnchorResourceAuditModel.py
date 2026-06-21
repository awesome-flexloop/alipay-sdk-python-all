#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveAnchorResourceAuditModel(AlipayModel):
    access_token: Optional[str] = None
    interactive_name: Optional[str] = None
    public_id: Optional[str] = None
    resource_list: Optional[str] = None
    resource_type: Optional[str] = None
