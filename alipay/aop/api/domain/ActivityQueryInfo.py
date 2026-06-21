#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityQueryInfo(AlipayModel):
    new_user_template: Optional[str] = None
    old_user_template: Optional[str] = None
    query_app_id: Optional[str] = None
