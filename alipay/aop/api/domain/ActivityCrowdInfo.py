#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityCrowdInfo(AlipayModel):
    crowd_rule_name: Optional[str] = None
    crowd_type: Optional[str] = None
    enterprise_id_list: Optional[str] = None
    limit_type: Optional[str] = None
