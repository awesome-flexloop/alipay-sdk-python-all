#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderUserinfoNpassporterCreateModel(AlipayModel):
    identity_card: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone: Optional[str] = None
    project_id: Optional[str] = None
