#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTaskExtSyncModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_id: Optional[str] = None
    channel: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    sync_type: Optional[str] = None
    type: Optional[str] = None
