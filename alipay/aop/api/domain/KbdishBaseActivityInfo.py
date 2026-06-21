#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishBaseActivityInfo(AlipayModel):
    activity_clause_url: Optional[str] = None
    activity_id: Optional[str] = None
    activity_remark: Optional[str] = None
    activity_type: Optional[str] = None
    activity_value: Optional[str] = None
