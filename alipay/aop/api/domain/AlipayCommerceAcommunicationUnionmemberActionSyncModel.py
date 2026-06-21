#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationUnionmemberActionSyncModel(AlipayModel):
    action: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    execute_time: Optional[str] = None
    flow_id: Optional[str] = None
    mobile: Optional[str] = None
    out_user_id: Optional[str] = None
    params: Optional[str] = None
