#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpCommissionDetailQueryModel(AlipayModel):
    commission_scene: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_logon_id: Optional[str] = None
