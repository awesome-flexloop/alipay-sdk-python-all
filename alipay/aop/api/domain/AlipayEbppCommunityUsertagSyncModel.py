#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppCommunityUsertagSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    audit_status: Optional[str] = None
    community_short_name: Optional[str] = None
    open_id: Optional[str] = None
    out_community_id: Optional[str] = None
    out_user_id: Optional[str] = None
    user_tag: Optional[str] = None
