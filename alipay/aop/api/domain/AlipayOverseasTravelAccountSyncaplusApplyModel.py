#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelAccountSyncaplusApplyModel(AlipayModel):
    aplus_owner_email: Optional[str] = None
    aplus_owner_id: Optional[str] = None
    aplus_owner_name: Optional[str] = None
    cn_owner_id: Optional[str] = None
    cn_owner_ids: Optional[str] = None
    cn_trade_pid: Optional[str] = None
