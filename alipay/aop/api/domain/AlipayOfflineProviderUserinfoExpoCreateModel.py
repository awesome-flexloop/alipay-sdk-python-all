#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderUserinfoExpoCreateModel(AlipayModel):
    company_name: Optional[str] = None
    identity_card: Optional[str] = None
    meeting_role: Optional[str] = None
    phone: Optional[str] = None
    remark: Optional[str] = None
    tag_code: Optional[str] = None
    tag_name: Optional[str] = None
    time_uuid: Optional[str] = None
