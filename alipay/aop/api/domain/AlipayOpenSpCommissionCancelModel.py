#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CancelCommissionInfo import CancelCommissionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpCommissionCancelModel(AlipayModel):
    action: Optional[str] = None
    commission_list: Optional[List[CancelCommissionInfo]] = None
    commission_scene: Optional[str] = None
    handle_type: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_logon_id: Optional[str] = None
