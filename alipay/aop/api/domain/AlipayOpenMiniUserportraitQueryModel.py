#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniUserportraitQueryModel(AlipayModel):
    date_scope: Optional[str] = None
    portrait_type: Optional[str] = None
    user_type: Optional[str] = None
