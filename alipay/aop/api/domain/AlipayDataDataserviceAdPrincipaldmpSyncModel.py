#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdPrincipaldmpSyncModel(AlipayModel):
    biz_token: Optional[str] = None
    data_id: Optional[str] = None
    data_name: Optional[str] = None
    principal_tag: Optional[str] = None
    strategy: Optional[str] = None
