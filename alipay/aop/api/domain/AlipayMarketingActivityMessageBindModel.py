#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityMessageBindModel(AlipayModel):
    activity_id: Optional[str] = None
    merchant_id: Optional[str] = None
    notify_appid: Optional[str] = None
