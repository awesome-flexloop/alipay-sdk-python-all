#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterInclusioneventdataCreateModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_time: Optional[str] = None
    biz_type: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    user_tag: Optional[str] = None
