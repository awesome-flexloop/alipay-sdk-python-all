#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppFamilyShareSyncModel(AlipayModel):
    open_id: Optional[str] = None
    share_expired: Optional[str] = None
    share_open_id: Optional[str] = None
    share_sku_expired: Optional[str] = None
    share_target: Optional[str] = None
    share_target_expire: Optional[str] = None
    share_target_type: Optional[str] = None
    share_uid: Optional[str] = None
    sku: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
