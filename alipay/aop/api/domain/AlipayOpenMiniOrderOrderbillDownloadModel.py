#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderOrderbillDownloadModel(AlipayModel):
    bill_date: Optional[str] = None
    bill_type: Optional[str] = None
    mini_app_id: Optional[str] = None
