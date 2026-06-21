#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntstarshipHomeQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    app_version: Optional[str] = None
    source: Optional[str] = None
