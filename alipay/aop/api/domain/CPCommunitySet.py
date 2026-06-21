#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CPCommunitySet(AlipayModel):
    community_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    out_community_id: Optional[str] = None
    status: Optional[str] = None
