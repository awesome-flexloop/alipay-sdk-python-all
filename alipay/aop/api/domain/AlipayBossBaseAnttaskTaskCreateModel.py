#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AntTask import AntTask
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseAnttaskTaskCreateModel(AlipayModel):
    auth_key: Optional[str] = None
    date_time: Optional[str] = None
    signature: Optional[str] = None
    task: Optional[AntTask] = None
