#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DonateBillInfo(AlipayModel):
    donate_date: Optional[str] = None
    donate_doorsill: Optional[str] = None
    project_id: Optional[str] = None
    project_title: Optional[str] = None
