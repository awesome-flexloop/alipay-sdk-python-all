#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerPrivatestatusSyncModel(AlipayModel):
    equip_id: Optional[str] = None
    open_id: Optional[str] = None
    operator_uid: Optional[str] = None
    status: Optional[str] = None
    sync_timestamp: Optional[str] = None
    user_id: Optional[str] = None
