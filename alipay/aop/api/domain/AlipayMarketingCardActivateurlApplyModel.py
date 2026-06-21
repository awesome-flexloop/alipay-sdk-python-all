#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardActivateurlApplyModel(AlipayModel):
    callback: Optional[str] = None
    follow_app_id: Optional[str] = None
    out_string: Optional[str] = None
    template_id: Optional[str] = None
