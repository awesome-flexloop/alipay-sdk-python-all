#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseReliableauthSyncModel(AlipayModel):
    access_channel: Optional[str] = None
    enterprise_code: Optional[str] = None
    enterprise_id: Optional[str] = None
    enterprise_name: Optional[str] = None
