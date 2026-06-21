#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCplifeBasicserviceModifyModel(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    community_id: Optional[str] = None
    external_invoke_address: Optional[str] = None
    service_expires: Optional[str] = None
    service_type: Optional[str] = None
    status: Optional[str] = None
