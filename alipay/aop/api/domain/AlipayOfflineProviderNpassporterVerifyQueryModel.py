#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterVerifyQueryModel(AlipayModel):
    mac_address: Optional[str] = None
    minutes_ago: Optional[str] = None
    open_id: Optional[str] = None
    phone_number: Optional[str] = None
    project_id: Optional[str] = None
    user_id: Optional[str] = None
