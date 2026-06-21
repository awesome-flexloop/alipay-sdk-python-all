#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOpenbizmockPidwhiteModifyModel(AlipayModel):
    app_number: Optional[str] = None
